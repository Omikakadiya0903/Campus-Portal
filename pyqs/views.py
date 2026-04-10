from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import QuestionPaper

@login_required
def upload(request):
    if request.method == 'POST':
        program = request.POST.get('program', 'BTech')
        course = request.POST.get('course')
        subject = request.POST.get('subject')
        semester = request.POST.get('semester')
        year = request.POST.get('year')
        file = request.FILES.get('file')
        if file:
            QuestionPaper.objects.create(
                program=program, course=course, subject=subject, semester=semester,
                year=year, file=file, uploaded_by=request.user
            )
            messages.success(request, '✅ Question paper uploaded successfully!')
            return redirect('pyqs:list')
        messages.error(request, 'Please select a file to upload.')
    return render(request, 'pyqs/upload.html')

@login_required
def paper_list(request):
    program_filter = request.GET.get('program', '')
    course_filter = request.GET.get('course', '')
    subject_filter = request.GET.get('subject', '')
    semester_filter = request.GET.get('semester', '')
    qs = QuestionPaper.objects.all().order_by('-uploaded_at')
    if program_filter:
        qs = qs.filter(program=program_filter)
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
        'program_filter': program_filter, 'course_filter': course_filter,
        'subject_filter': subject_filter, 'semester_filter': semester_filter, 
        'semesters': semesters
    })

@login_required
def edit_paper(request, pk):
    paper = get_object_or_404(QuestionPaper, pk=pk)
    if paper.uploaded_by != request.user and not request.user.is_superuser and request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Permission denied.')
        return redirect('pyqs:list')
    
    if request.method == 'POST':
        paper.program = request.POST.get('program', paper.program)
        paper.course = request.POST.get('course')
        paper.subject = request.POST.get('subject')
        paper.semester = request.POST.get('semester')
        paper.year = request.POST.get('year')
        if request.FILES.get('file'):
            paper.file = request.FILES.get('file')
        paper.save()
        messages.success(request, '✅ Question paper updated!')
        return redirect('pyqs:list')
    return render(request, 'pyqs/edit.html', {'paper': paper})

@login_required
def delete_paper(request, pk):
    paper = get_object_or_404(QuestionPaper, pk=pk)
    if paper.uploaded_by == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        paper.delete()
        messages.success(request, '✅ Question paper deleted.')
    else:
        messages.error(request, 'Permission denied.')
    return redirect('pyqs:list')
