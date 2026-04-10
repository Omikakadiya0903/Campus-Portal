from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Project

@login_required
def upload_project(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        domain = request.POST.get('domain')
        description = request.POST.get('description')
        github_link = request.POST.get('github_link')
        file = request.FILES.get('file')
        report_pdf = request.FILES.get('report_pdf')
        Project.objects.create(title=title, domain=domain, github_link=github_link,
            description=description, file=file, report_pdf=report_pdf, uploaded_by=request.user)
        messages.success(request, '✅ Project uploaded successfully!')
        return redirect('projectext:list')
    return render(request, 'projectext/upload.html')

@login_required
def project_list(request):
    domain_filter = request.GET.get('domain', '')
    qs = Project.objects.all().order_by('-uploaded_at')
    if domain_filter:
        qs = qs.filter(domain__icontains=domain_filter)
    domains = Project.objects.values_list('domain', flat=True).distinct()
    return render(request, 'projectext/list.html', {
        'projects': qs, 'domains': domains,
        'domain_filter': domain_filter,
    })

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projectext/detail.html', {'project': project})

@login_required
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.uploaded_by != request.user and not request.user.is_superuser and request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Permission denied.')
        return redirect('projectext:detail', pk=pk)
    
    if request.method == 'POST':
        project.title = request.POST.get('title')
        project.domain = request.POST.get('domain')
        project.description = request.POST.get('description')
        project.github_link = request.POST.get('github_link')
        if request.FILES.get('file'):
            project.file = request.FILES.get('file')
        if request.FILES.get('report_pdf'):
            project.report_pdf = request.FILES.get('report_pdf')
        project.save()
        messages.success(request, '✅ Project updated!')
        return redirect('projectext:detail', pk=pk)
    return render(request, 'projectext/edit.html', {'project': project})

@login_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.uploaded_by == request.user or request.user.is_superuser or request.user.role in ('admin', 'teacher'):
        project.delete()
        messages.success(request, '✅ Project deleted.')
    else:
        messages.error(request, 'Permission denied.')
    return redirect('projectext:list')
