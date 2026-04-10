from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Count, Avg
import json
import numpy as np

from .models import FAQEntry, ChatFeedback

# ─────────────────────────────────────────────
# TF-IDF Engine (lazy-loaded, module-level cache)
# ─────────────────────────────────────────────

_tfidf_vectorizer = None
_tfidf_matrix = None
_faq_cache = []          # list of FAQEntry objects matching the matrix rows
_cache_version = None    # invalidation: compare FAQEntry.objects.count()


def _build_tfidf_engine():
    """Build / rebuild the TF-IDF matrix from active FAQEntry records."""
    global _tfidf_vectorizer, _tfidf_matrix, _faq_cache, _cache_version

    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    faqs = list(FAQEntry.objects.filter(is_active=True).order_by('id'))
    if not faqs:
        _tfidf_vectorizer = None
        _tfidf_matrix = None
        _faq_cache = []
        _cache_version = 0
        return

    corpus = [faq.question for faq in faqs]
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1,
        stop_words='english',
        analyzer='word',
        lowercase=True,
    )
    matrix = vectorizer.fit_transform(corpus)

    _tfidf_vectorizer = vectorizer
    _tfidf_matrix = matrix
    _faq_cache = faqs
    _cache_version = len(faqs)


def _get_engine():
    """Return engine, rebuilding if DB has changed (new FAQs added)."""
    from sklearn.metrics.pairwise import cosine_similarity as _cs
    current_count = FAQEntry.objects.filter(is_active=True).count()
    if _tfidf_vectorizer is None or current_count != _cache_version:
        _build_tfidf_engine()
    return _tfidf_vectorizer, _tfidf_matrix, _faq_cache


def get_bot_response(user_input, session_context=None):
    """
    Returns (response_text, confidence_0_to_1, faq_id_or_None).
    Uses TF-IDF cosine similarity against FAQEntry records.
    Falls back to a helpful no-match message if confidence < threshold.
    """
    from sklearn.metrics.pairwise import cosine_similarity

    THRESHOLD = 0.15   # below this → "I don't know"
    TOP_K = 1

    vectorizer, matrix, faqs = _get_engine()

    if vectorizer is None or not faqs:
        return (
            "I'm still being set up! Ask an admin to run `seed_faqs`. "
            "In the meantime, try: Wellness, PYQs, Attendance, Guest Rooms, Canteen.",
            0.0,
            None,
        )

    query_vec = vectorizer.transform([user_input.lower()])
    scores = cosine_similarity(query_vec, matrix).flatten()
    best_idx = int(np.argmax(scores))
    best_score = float(scores[best_idx])

    if best_score < THRESHOLD:
        return (
            "I'm not sure about that. Try asking about: "
            "<em>Wellness, PYQs, Attendance, Buggy Analytics, Guest Rooms, "
            "Canteen, Peer Learning, Partner Finder,</em> or <em>Projects</em>. "
            "Type <code>help</code> for a full list.",
            best_score,
            None,
        )

    faq = faqs[best_idx]
    return (faq.answer, best_score, faq.id)


# ─────────────────────────────────────────────
# Views
# ─────────────────────────────────────────────

@login_required
def chat_view(request):
    # Pre-warm engine on page load
    _get_engine()
    return render(request, 'chatbot/chat.html')


@login_required
def chat_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid method'}, status=405)

    data = json.loads(request.body)
    user_msg = data.get('message', '').strip()
    if not user_msg:
        return JsonResponse({'error': 'Empty message'}, status=400)

    # Retrieve session context (last 3 exchanges)
    history = request.session.get('chat_history', [])

    response_text, confidence, faq_id = get_bot_response(user_msg, history)

    # Update session context
    history.append({'user': user_msg, 'bot': response_text, 'faq_id': faq_id})
    request.session['chat_history'] = history[-3:]   # keep last 3
    request.session.modified = True

    return JsonResponse({
        'response': response_text,
        'confidence': round(confidence * 100, 1),
        'faq_id': faq_id,
    })


@login_required
def feedback_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid method'}, status=405)

    data = json.loads(request.body)
    try:
        faq_entry = None
        faq_id = data.get('faq_id')
        if faq_id:
            faq_entry = FAQEntry.objects.filter(pk=faq_id).first()

        ChatFeedback.objects.create(
            user=request.user,
            user_input=data.get('user_input', '')[:500],
            bot_response=data.get('bot_response', '')[:1000],
            faq_entry=faq_entry,
            confidence=data.get('confidence', 0.0) / 100,
            helpful=bool(data.get('helpful', True)),
        )
        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@login_required
def insights_view(request):
    if request.user.role not in ('teacher', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')

    # Questions where bot was not helpful
    disliked = ChatFeedback.objects.filter(helpful=False).order_by('-timestamp')[:50]

    # Low-confidence interactions (bot was uncertain)
    low_conf = ChatFeedback.objects.filter(confidence__lt=0.40).order_by('-timestamp')[:50]

    # Top asked topics (by FAQ module)
    top_modules = (
        ChatFeedback.objects
        .filter(faq_entry__isnull=False)
        .values('faq_entry__module')
        .annotate(count=Count('id'))
        .order_by('-count')[:10]
    )

    # Overall stats
    total_chats = ChatFeedback.objects.count()
    helpful_count = ChatFeedback.objects.filter(helpful=True).count()
    satisfaction = round((helpful_count / total_chats * 100), 1) if total_chats else 0

    return render(request, 'chatbot/insights.html', {
        'disliked': disliked,
        'low_conf': low_conf,
        'top_modules': top_modules,
        'total_chats': total_chats,
        'helpful_count': helpful_count,
        'satisfaction': satisfaction,
    })
