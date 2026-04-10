from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import WellnessQuery, CounsellingSession

@login_required
def submit_query(request):
    sessions = CounsellingSession.objects.filter(student=request.user).order_by('-created_at')
    if request.method == 'POST':
        description = request.POST.get('description')
        preferred_date = request.POST.get('preferred_date')
        preferred_slot = request.POST.get('preferred_slot')
        query = WellnessQuery.objects.create(student=request.user, description=description)
        if preferred_date and preferred_slot:
            CounsellingSession.objects.create(
                student=request.user, query=query,
                preferred_date=preferred_date, preferred_slot=preferred_slot
            )
        messages.success(request, '✅ Wellness query submitted and counselling session booked!')
        return redirect('wellness:submit')
    queries = WellnessQuery.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'wellness/submit_query.html', {'queries': queries, 'sessions': sessions})

@login_required
def teacher_dashboard(request):
    if request.user.role not in ('teacher', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')
    queries = WellnessQuery.objects.all().order_by('-created_at')
    sessions = CounsellingSession.objects.all().order_by('-created_at')
    if request.method == 'POST':
        query_id = request.POST.get('query_id')
        response = request.POST.get('teacher_response')
        status = request.POST.get('status')
        q = get_object_or_404(WellnessQuery, pk=query_id)
        q.teacher_response = response
        q.status = status
        q.save()
        messages.success(request, 'Query updated!')
        return redirect('wellness:teacher_dashboard')
    return render(request, 'wellness/teacher_dashboard.html', {'queries': queries, 'sessions': sessions})

@login_required
def session_history(request):
    sessions = CounsellingSession.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'wellness/session_history.html', {'sessions': sessions})

@login_required
def delete_query(request, pk):
    query = get_object_or_404(WellnessQuery, pk=pk)
    if query.student == request.user and query.status == 'pending':
        query.delete()
        messages.success(request, '✅ Wellness query deleted successfully.')
    else:
        messages.error(request, 'You cannot delete this query. It may already be under review.')
    return redirect('wellness:submit')

@login_required
def cancel_session(request, pk):
    session = get_object_or_404(CounsellingSession, pk=pk)
    if session.student == request.user and session.status in ['requested', 'confirmed']:
        session.status = 'cancelled'
        session.save()
        if session.query and session.query.status == 'pending':
            session.query.delete() # Automatically remove the pending query as well to avoid confusion
        messages.success(request, '✅ Counselling session cancelled.')
    else:
        messages.error(request, 'You cannot cancel this session.')
    return redirect('wellness:history')

@login_required
def edit_session(request, pk):
    session = get_object_or_404(CounsellingSession, pk=pk)
    if session.student != request.user or session.status not in ['requested', 'confirmed']:
        messages.error(request, 'You cannot edit this session.')
        return redirect('wellness:history')

    if request.method == 'POST':
        session.preferred_date = request.POST.get('preferred_date')
        session.preferred_slot = request.POST.get('preferred_slot')
        session.save()
        messages.success(request, '✅ Session updated successfully.')
        return redirect('wellness:history')
    
    return render(request, 'wellness/edit_session.html', {'session': session})
