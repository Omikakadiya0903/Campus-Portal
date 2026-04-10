from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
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

@login_required
def edit_record(request, pk):
    record = get_object_or_404(AttendanceRecord, pk=pk, student=request.user)
    if request.method == 'POST':
        record.course = request.POST.get('course')
        record.date = request.POST.get('date')
        record.status = request.POST.get('status')
        try:
            record.save()
            messages.success(request, '✅ Attendance record updated!')
            return redirect('attendance:input')
        except IntegrityError:
            messages.error(request, 'An attendance record for this course on this date already exists.')
    return render(request, 'attendance/edit.html', {'record': record})

@login_required
def delete_record(request, pk):
    record = get_object_or_404(AttendanceRecord, pk=pk, student=request.user)
    record.delete()
    messages.success(request, '✅ Attendance record deleted.')
    return redirect('attendance:input')

@login_required
def edit_course(request, course_name):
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
        messages.success(request, f'✅ Attendance record for {course} saved!')
        return redirect('attendance:dashboard')
        
    records = AttendanceRecord.objects.filter(student=request.user, course=course_name).order_by('-date')
    return render(request, 'attendance/input.html', {'records': records, 'prefill_course': course_name})

@login_required
def delete_course(request, course_name):
    records = AttendanceRecord.objects.filter(student=request.user, course=course_name)
    if records.exists():
        records.delete()
        messages.success(request, f'✅ Course "{course_name}" and all local records deleted.')
    return redirect('attendance:dashboard')
