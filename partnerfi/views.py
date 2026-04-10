from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ProjectInterest, PartnerRequest

@login_required
def post_interest(request):
    my_interests = ProjectInterest.objects.filter(student=request.user).prefetch_related('requests__sender')
    if request.method == 'POST':
        course = request.POST.get('course')
        description = request.POST.get('interest_description')
        ProjectInterest.objects.create(student=request.user, course=course, interest_description=description)
        messages.success(request, '✅ Interest posted!')
        return redirect('partnerfi:post')
    return render(request, 'partnerfi/post.html', {'my_interests': my_interests})

@login_required
def search_partners(request):
    course_filter = request.GET.get('course', '')
    keyword = request.GET.get('keyword', '')
    qs = ProjectInterest.objects.filter(is_closed=False).order_by('-created_at')
    
    if course_filter:
        qs = qs.filter(course__icontains=course_filter)
    if keyword:
        qs = qs.filter(interest_description__icontains=keyword)
        
    courses = ProjectInterest.objects.values_list('course', flat=True).distinct()
    
    my_requests = {r.interest_id: r.status for r in PartnerRequest.objects.filter(sender=request.user)}
    qs = list(qs)
    for q in qs:
        q.my_req_status = my_requests.get(q.id)
    
    return render(request, 'partnerfi/search.html', {
        'interests': qs, 'courses': courses,
        'course_filter': course_filter, 'keyword': keyword,
        'my_requests': my_requests,
    })

@login_required
def edit_interest(request, pk):
    interest = get_object_or_404(ProjectInterest, pk=pk)
    if interest.student != request.user and not request.user.is_superuser and request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Permission denied.')
        return redirect('partnerfi:post')
    
    if request.method == 'POST':
        interest.course = request.POST.get('course')
        interest.interest_description = request.POST.get('interest_description')
        interest.save()
        messages.success(request, '✅ Interest updated!')
        return redirect('partnerfi:post')
    return render(request, 'partnerfi/edit.html', {'interest': interest})

@login_required
def delete_interest(request, pk):
    interest = get_object_or_404(ProjectInterest, pk=pk)
    if interest.student == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        interest.delete()
        messages.success(request, '✅ Interest deleted.')
    else:
        messages.error(request, 'Permission denied.')
    return redirect('partnerfi:post')

@login_required
def toggle_status(request, pk):
    interest = get_object_or_404(ProjectInterest, pk=pk)
    if interest.student == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        interest.is_closed = not interest.is_closed
        interest.save()
        status_text = "Closed" if interest.is_closed else "Open"
        messages.success(request, f'✅ Interest marked as {status_text}.')
    else:
        messages.error(request, 'Permission denied.')
    return redirect('partnerfi:post')

@login_required
def send_request(request, pk):
    interest = get_object_or_404(ProjectInterest, pk=pk)
    if interest.student == request.user:
        messages.error(request, "You cannot send a request to yourself.")
        return redirect('partnerfi:search')
        
    req, created = PartnerRequest.objects.get_or_create(interest=interest, sender=request.user)
    if created:
        messages.success(request, f"✅ Partner request sent to {interest.student.username}!")
    else:
        messages.info(request, "You have already sent a request.")
    return redirect('partnerfi:search')

@login_required
def accept_request(request, req_id):
    req = get_object_or_404(PartnerRequest, pk=req_id, interest__student=request.user)
    req.status = 'accepted'
    req.save()
    messages.success(request, f"✅ You accepted {req.sender.username}'s partner request!")
    return redirect('partnerfi:post')

@login_required
def reject_request(request, req_id):
    req = get_object_or_404(PartnerRequest, pk=req_id, interest__student=request.user)
    req.status = 'rejected'
    req.save()
    messages.success(request, f"You rejected {req.sender.username}'s partner request.")
    return redirect('partnerfi:post')
