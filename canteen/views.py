from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Canteen, Feedback
from django.db.models import Avg

@login_required
def canteen_list(request):
    canteens = Canteen.objects.annotate(avg_rating=Avg('feedbacks__rating'))
    return render(request, 'canteen/list.html', {'canteens': canteens})

@login_required
def canteen_detail(request, pk):
    canteen = get_object_or_404(Canteen, pk=pk)
    feedbacks = canteen.feedbacks.all().order_by('-created_at')
    avg_rating = feedbacks.aggregate(Avg('rating'))['rating__avg']
    if request.method == 'POST':
        comment = request.POST.get('comment')
        rating = request.POST.get('rating')
        Feedback.objects.create(canteen=canteen, student=request.user, comment=comment, rating=rating)
        messages.success(request, '✅ Feedback submitted!')
        return redirect('canteen:detail', pk=pk)
    return render(request, 'canteen/detail.html', {
        'canteen': canteen, 'feedbacks': feedbacks, 'avg_rating': avg_rating
    })
