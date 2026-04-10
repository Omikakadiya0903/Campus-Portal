from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import DiscussionPost, Reply

@login_required
def post_list(request):
    course_filter = request.GET.get('course', '')
    from django.db.models import Count
    qs = DiscussionPost.objects.annotate(reply_count=Count('replies')).order_by('-created_at')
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

@login_required
def edit_post(request, pk):
    post = get_object_or_404(DiscussionPost, pk=pk)
    if post.student != request.user and not request.user.is_superuser and request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'You do not have permission to edit this post.')
        return redirect('helpgroup:detail', pk=pk)
    
    if request.method == 'POST':
        post.course = request.POST.get('course')
        post.title = request.POST.get('title')
        post.message = request.POST.get('message')
        post.save()
        messages.success(request, '✅ Post updated!')
        return redirect('helpgroup:detail', pk=pk)
    return render(request, 'helpgroup/edit_post.html', {'post': post})

@login_required
def delete_post(request, pk):
    post = get_object_or_404(DiscussionPost, pk=pk)
    if post.student == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        post.delete()
        messages.success(request, '✅ Post deleted.')
    else:
        messages.error(request, 'You do not have permission to delete this post.')
    return redirect('helpgroup:list')

@login_required
def edit_reply(request, pk):
    reply = get_object_or_404(Reply, pk=pk)
    if reply.student != request.user and not request.user.is_superuser and request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'You do not have permission to edit this reply.')
        return redirect('helpgroup:detail', pk=reply.post.pk)
    
    if request.method == 'POST':
        reply.message = request.POST.get('message')
        reply.save()
        messages.success(request, '✅ Reply updated!')
        return redirect('helpgroup:detail', pk=reply.post.pk)
    return render(request, 'helpgroup/edit_reply.html', {'reply': reply})

@login_required
def delete_reply(request, pk):
    reply = get_object_or_404(Reply, pk=pk)
    post_pk = reply.post.pk
    if reply.student == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        reply.delete()
        messages.success(request, '✅ Reply deleted.')
    else:
        messages.error(request, 'You do not have permission to delete this reply.')
    return redirect('helpgroup:detail', pk=post_pk)
