from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ProjectInterest

@login_required
def post_interest(request):
    my_interests = ProjectInterest.objects.filter(student=request.user)
    if request.method == 'POST':
        course = request.POST.get('course')
        description = request.POST.get('interest_description')
        ProjectInterest.objects.create(student=request.user, course=course, interest_description=description)
        messages.success(request, '✅ Interest posted!')
        return redirect('partnerfi:search')
    return render(request, 'partnerfi/post.html', {'my_interests': my_interests})

@login_required
def search_partners(request):
    course_filter = request.GET.get('course', '')
    keyword = request.GET.get('keyword', '')
    qs = ProjectInterest.objects.exclude(student=request.user).order_by('-created_at')
    if course_filter:
        qs = qs.filter(course__icontains=course_filter)
    if keyword:
        qs = qs.filter(interest_description__icontains=keyword)
    courses = ProjectInterest.objects.values_list('course', flat=True).distinct()
    return render(request, 'partnerfi/search.html', {
        'interests': qs, 'courses': courses,
        'course_filter': course_filter, 'keyword': keyword,
    })
