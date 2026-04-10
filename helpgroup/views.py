from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import DiscussionPost, Reply

@login_required
def post_list(request):
    course_filter = request.GET.get('course', '')
    qs = DiscussionPost.objects.all().order_by('-created_at')
    if course_filter:
        qs = qs.filter(course__icontains=course_filter)
    courses = DiscussionPost.objects.values_list('course', flat=True).distinct()
    return render(request, 'helpgroup/list.html', {'posts': qs, 'courses': courses, 'course_filter': course_filter})

@login_required
def create_post(request):
    if request.method == 'POST':
        course = request.POST.get('course')
        title = request.POST.get('title')
        message = request.POST.get('message')
        DiscussionPost.objects.create(student=request.user, course=course, title=title, message=message)
        messages.success(request, '✅ Discussion post created!')
        return redirect('helpgroup:list')
    return render(request, 'helpgroup/create.html')

@login_required
def post_detail(request, pk):
    post = get_object_or_404(DiscussionPost, pk=pk)
    if request.method == 'POST':
        message = request.POST.get('message')
        Reply.objects.create(post=post, student=request.user, message=message)
        messages.success(request, '✅ Reply added!')
        return redirect('helpgroup:detail', pk=pk)
    replies = post.replies.all().order_by('created_at')
    return render(request, 'helpgroup/detail.html', {'post': post, 'replies': replies})
