from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Project

@login_required
def upload_project(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        subject = request.POST.get('subject')
        domain = request.POST.get('domain')
        description = request.POST.get('description')
        file = request.FILES.get('file')
        Project.objects.create(title=title, subject=subject, domain=domain,
            description=description, file=file, uploaded_by=request.user)
        messages.success(request, '✅ Project uploaded successfully!')
        return redirect('projectext:list')
    return render(request, 'projectext/upload.html')

@login_required
def project_list(request):
    subject_filter = request.GET.get('subject', '')
    domain_filter = request.GET.get('domain', '')
    qs = Project.objects.all().order_by('-uploaded_at')
    if subject_filter:
        qs = qs.filter(subject__icontains=subject_filter)
    if domain_filter:
        qs = qs.filter(domain__icontains=domain_filter)
    subjects = Project.objects.values_list('subject', flat=True).distinct()
    domains = Project.objects.values_list('domain', flat=True).distinct()
    return render(request, 'projectext/list.html', {
        'projects': qs, 'subjects': subjects, 'domains': domains,
        'subject_filter': subject_filter, 'domain_filter': domain_filter,
    })

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projectext/detail.html', {'project': project})
