from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from django.db.models import Count
from .models import AttendanceRecord, CourseCriteria
from accounts.models import CustomUser
from collections import defaultdict
import math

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


@login_required
def risk_dashboard(request):
    """Attendance risk analysis — students see their own data, teachers/admins see all."""
    is_teacher = request.user.role in ('teacher', 'admin')

    if is_teacher:
        all_records = AttendanceRecord.objects.select_related('student').all()
    else:
        all_records = AttendanceRecord.objects.select_related('student').filter(student=request.user)

    all_criteria = {c.course: c.min_attendance_pct for c in CourseCriteria.objects.all()}

    # ── Per (student, course) aggregation ─────────────────────────────────────
    student_course_map = defaultdict(lambda: {'total': 0, 'present': 0, 'student': None})
    for rec in all_records:
        key = (rec.student_id, rec.course)
        student_course_map[key]['total'] += 1
        student_course_map[key]['student'] = rec.student
        if rec.status == 'present':
            student_course_map[key]['present'] += 1

    risk_rows = []
    for (student_id, course), data in student_course_map.items():
        total = data['total']
        present = data['present']
        absent = total - present
        pct = round((present / total) * 100, 1) if total > 0 else 0
        
        min_pct = all_criteria.get(course, 75)
        min_frac = min_pct / 100.0

        # Classes they can still miss and stay above min criteria
        # Formula: present >= min_frac * (total + m)  => m <= present/min_frac - total
        safe_misses = math.floor(present / min_frac - total) if pct > 0 else 0

        if pct < (min_pct - 15):
            risk_level = 'critical'
        elif pct < min_pct:
            risk_level = 'warning'
        else:
            risk_level = 'safe'

        risk_rows.append({
            'student': data['student'],
            'course': course,
            'total': total,
            'present': present,
            'absent': absent,
            'pct': pct,
            'min_pct': min_pct,
            'risk_level': risk_level,
            'safe_misses': max(safe_misses, 0),
            'already_at_risk': safe_misses < 0,
        })

    # Sort: critical first, then warning, then safe; within group by pct asc
    risk_order = {'critical': 0, 'warning': 1, 'safe': 2}
    risk_rows.sort(key=lambda r: (risk_order[r['risk_level']], r['pct']))

    # ── Summary stats ──────────────────────────────────────────────────────────
    total_students = all_records.values('student').distinct().count()
    critical_count = sum(1 for r in risk_rows if r['risk_level'] == 'critical')
    warning_count  = sum(1 for r in risk_rows if r['risk_level'] == 'warning')
    safe_count     = sum(1 for r in risk_rows if r['risk_level'] == 'safe')
    avg_attendance = round(sum(r['pct'] for r in risk_rows) / len(risk_rows), 1) if risk_rows else 0

    # ── Day-of-week absenteeism ────────────────────────────────────────────────
    DAY_NAMES = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_absent_counts = defaultdict(int)
    day_total_counts = defaultdict(int)
    for rec in all_records:
        dow = rec.date.weekday()   # 0=Mon … 6=Sun
        day_total_counts[dow] += 1
        if rec.status == 'absent':
            day_absent_counts[dow] += 1

    day_data = []
    for i in range(6):  # Mon–Sat
        total_d = day_total_counts.get(i, 0)
        absent_d = day_absent_counts.get(i, 0)
        pct_d = round((absent_d / total_d) * 100) if total_d > 0 else 0
        day_data.append({'day': DAY_NAMES[i][:3], 'absent': absent_d, 'total': total_d, 'pct': pct_d})

    max_day_pct = max((d['pct'] for d in day_data), default=1) or 1

    # ── Heatmap: unique students × courses ────────────────────────────────────
    all_students = sorted(
        {r['student'] for r in risk_rows},
        key=lambda u: u.get_full_name() or u.username
    )
    all_courses = sorted({r['course'] for r in risk_rows})

    # Build lookup: (student_id, course) -> risk_level / pct
    lookup = {(r['student'].id, r['course']): r for r in risk_rows}

    heatmap_rows = []
    for student in all_students:
        cells = []
        for course in all_courses:
            row = lookup.get((student.id, course))
            cells.append({
                'course': course,
                'risk_level': row['risk_level'] if row else 'na',
                'pct': row['pct'] if row else None,
            })
        heatmap_rows.append({'student': student, 'cells': cells})

    # Limit heatmap to 20 students max to keep it readable
    heatmap_rows = heatmap_rows[:20]

    return render(request, 'attendance/risk_dashboard.html', {
        'risk_rows': risk_rows,
        'total_students': total_students,
        'critical_count': critical_count,
        'warning_count': warning_count,
        'safe_count': safe_count,
        'avg_attendance': avg_attendance,
        'day_data': day_data,
        'max_day_pct': max_day_pct,
        'all_courses': all_courses,
        'heatmap_rows': heatmap_rows,
    })
