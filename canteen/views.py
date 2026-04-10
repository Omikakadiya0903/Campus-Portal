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
@login_required
def add_canteen(request):
    if request.user.role not in ('admin', 'teacher') and not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('canteen:list')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        location = request.POST.get('location')
        description = request.POST.get('description', '')
        opening_hours = request.POST.get('opening_hours', '')
        
        canteen = Canteen.objects.create(
            name=name, location=location, 
            description=description, opening_hours=opening_hours
        )
        if 'image' in request.FILES:
            canteen.image = request.FILES['image']
            canteen.save()
            
        messages.success(request, f'✅ Canteen {name} added!')
        return redirect('canteen:list')
    return render(request, 'canteen/add_canteen.html')

@login_required
def edit_canteen(request, pk):
    if request.user.role not in ('admin', 'teacher') and not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('canteen:list')
        
    canteen = get_object_or_404(Canteen, pk=pk)
    if request.method == 'POST':
        canteen.name = request.POST.get('name')
        canteen.location = request.POST.get('location')
        canteen.description = request.POST.get('description', '')
        canteen.opening_hours = request.POST.get('opening_hours', '')
        if 'image' in request.FILES:
            canteen.image = request.FILES['image']
        canteen.save()
        messages.success(request, f'✅ Canteen {canteen.name} updated!')
        return redirect('canteen:detail', pk=pk)
    return render(request, 'canteen/edit_canteen.html', {'canteen': canteen})

@login_required
def delete_canteen(request, pk):
    if request.user.role not in ('admin', 'teacher') and not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('canteen:list')
        
    canteen = get_object_or_404(Canteen, pk=pk)
    name = canteen.name
    canteen.delete()
    messages.success(request, f'✅ Canteen {name} deleted.')
    return redirect('canteen:list')
