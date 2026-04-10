from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import QuestionPaper

@login_required
def upload(request):
    if request.method == 'POST':
        course = request.POST.get('course')
        subject = request.POST.get('subject')
        semester = request.POST.get('semester')
        year = request.POST.get('year')
        file = request.FILES.get('file')
        if file:
            QuestionPaper.objects.create(
                course=course, subject=subject, semester=semester,
                year=year, file=file, uploaded_by=request.user
            )
            messages.success(request, '✅ Question paper uploaded successfully!')
            return redirect('pyqs:list')
        messages.error(request, 'Please select a file to upload.')
    return render(request, 'pyqs/upload.html')

@login_required
def paper_list(request):
    course_filter = request.GET.get('course', '')
    subject_filter = request.GET.get('subject', '')
    semester_filter = request.GET.get('semester', '')
    qs = QuestionPaper.objects.all().order_by('-uploaded_at')
    if course_filter:
        qs = qs.filter(course__icontains=course_filter)
    if subject_filter:
        qs = qs.filter(subject__icontains=subject_filter)
    if semester_filter:
        qs = qs.filter(semester=semester_filter)
    courses = QuestionPaper.objects.values_list('course', flat=True).distinct()
    
    semesters = []
    for i in range(1, 9):
        semesters.append({
            'num': str(i),
            'selected': semester_filter == str(i)
        })

    return render(request, 'pyqs/list.html', {
        'papers': qs, 'courses': courses,
        'course_filter': course_filter, 'subject_filter': subject_filter, 
        'semester_filter': semester_filter, 'semesters': semesters
    })
