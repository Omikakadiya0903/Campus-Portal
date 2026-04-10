from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import WellnessQuery, CounsellingSession

@login_required
def submit_query(request):
    sessions = CounsellingSession.objects.filter(student=request.user).order_by('-created_at')
    if request.method == 'POST':
        description = request.POST.get('description')
        preferred_date = request.POST.get('preferred_date')
        preferred_slot = request.POST.get('preferred_slot')
        query = WellnessQuery.objects.create(student=request.user, description=description)
        if preferred_date and preferred_slot:
            CounsellingSession.objects.create(
                student=request.user, query=query,
                preferred_date=preferred_date, preferred_slot=preferred_slot
            )
        messages.success(request, '✅ Wellness query submitted and counselling session booked!')
        return redirect('wellness:submit')
    queries = WellnessQuery.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'wellness/submit_query.html', {'queries': queries, 'sessions': sessions})

@login_required
def counsellor_dashboard(request):
    if request.user.role not in ('counsellor', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')
    queries = WellnessQuery.objects.all().order_by('-created_at')
    sessions = CounsellingSession.objects.all().order_by('-created_at')
    if request.method == 'POST':
        query_id = request.POST.get('query_id')
        response = request.POST.get('counsellor_response')
        status = request.POST.get('status')
        q = get_object_or_404(WellnessQuery, pk=query_id)
        q.counsellor_response = response
        q.status = status
        q.save()
        messages.success(request, 'Query updated!')
        return redirect('wellness:counsellor_dashboard')
    return render(request, 'wellness/counsellor_dashboard.html', {'queries': queries, 'sessions': sessions})

@login_required
def session_history(request):
    sessions = CounsellingSession.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'wellness/session_history.html', {'sessions': sessions})
