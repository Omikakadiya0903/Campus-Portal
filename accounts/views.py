from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser
from wellness.models import WellnessQuery, CounsellingSession
from pyqs.models import QuestionPaper
from helpgroup.models import DiscussionPost
from attendance.models import AttendanceRecord
from django.db.models import Avg

def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        role = request.POST.get('role', 'student')
        student_id = request.POST.get('student_id', '')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
            return redirect('accounts:register')

        user = CustomUser.objects.create_user(
            username=username, email=email, password=password,
            first_name=first_name, last_name=last_name,
            role=role, student_id=student_id
        )
        login(request, user)
        messages.success(request, 'Account created successfully!')
        return redirect('accounts:dashboard')
    return render(request, 'accounts/register.html')

def logout_view(request):
    logout(request)
    return redirect('accounts:login')

@login_required
def dashboard_view(request):
    ctx = {}
    if request.user.role == 'student':
        ctx['my_queries'] = WellnessQuery.objects.filter(student=request.user).count()
        ctx['my_sessions'] = CounsellingSession.objects.filter(student=request.user).count()
        ctx['my_posts'] = DiscussionPost.objects.filter(student=request.user).count()
        ctx['pyqs_count'] = QuestionPaper.objects.count()
        records = AttendanceRecord.objects.filter(student=request.user)
        if records.exists():
            present = records.filter(status='present').count()
            ctx['attendance_pct'] = round((present / records.count()) * 100, 1)
        else:
            ctx['attendance_pct'] = None
    elif request.user.role in ('counsellor', 'admin'):
        ctx['total_queries'] = WellnessQuery.objects.count()
        ctx['pending_queries'] = WellnessQuery.objects.filter(status='pending').count()
        ctx['total_sessions'] = CounsellingSession.objects.count()
        ctx['total_users'] = CustomUser.objects.filter(role='student').count()
    return render(request, 'accounts/dashboard.html', ctx)
