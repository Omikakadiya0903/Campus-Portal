from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AttendanceRecord
from collections import defaultdict

@login_required
def dashboard(request):
    records = AttendanceRecord.objects.filter(student=request.user)
    courses = records.values_list('course', flat=True).distinct()
    course_stats = []
    for course in courses:
        course_records = records.filter(course=course)
        total = course_records.count()
        present = course_records.filter(status='present').count()
        pct = round((present / total) * 100, 1) if total > 0 else 0
        course_stats.append({
            'course': course, 'total': total, 'present': present,
            'absent': total - present, 'pct': pct,
            'low': pct < 75,
        })
    return render(request, 'attendance/dashboard.html', {'course_stats': course_stats})

@login_required
def input_attendance(request):
    if request.method == 'POST':
        course = request.POST.get('course')
        date = request.POST.get('date')
        status = request.POST.get('status')
        obj, created = AttendanceRecord.objects.get_or_create(
            student=request.user, course=course, date=date,
            defaults={'status': status}
        )
        if not created:
            obj.status = status
            obj.save()
        messages.success(request, '✅ Attendance record saved!')
        return redirect('attendance:dashboard')
    records = AttendanceRecord.objects.filter(student=request.user).order_by('-date')
    return render(request, 'attendance/input.html', {'records': records})
