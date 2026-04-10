from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import TimetableEntry
from django.db.models import Count
from collections import defaultdict

@login_required
def input_timetable(request):
    entries = TimetableEntry.objects.filter(student=request.user)
    if request.method == 'POST':
        course = request.POST.get('course')
        day = request.POST.get('day_of_week')
        start = request.POST.get('start_time')
        end = request.POST.get('end_time')
        location = request.POST.get('location', '')
        TimetableEntry.objects.create(student=request.user, course=course,
            day_of_week=day, start_time=start, end_time=end, location=location)
        messages.success(request, '✅ Timetable entry added!')
        return redirect('buggy:input')
    return render(request, 'buggy/input.html', {'entries': entries})

@login_required
def edit_entry(request, pk):
    from django.shortcuts import get_object_or_404
    entry = get_object_or_404(TimetableEntry, pk=pk, student=request.user)
    if request.method == 'POST':
        entry.course = request.POST.get('course')
        entry.day_of_week = request.POST.get('day_of_week')
        entry.start_time = request.POST.get('start_time')
        entry.end_time = request.POST.get('end_time')
        entry.location = request.POST.get('location', '')
        entry.save()
        messages.success(request, '✅ Timetable entry updated!')
        return redirect('buggy:input')
    return render(request, 'buggy/edit.html', {'entry': entry})

@login_required
def delete_entry(request, pk):
    TimetableEntry.objects.filter(pk=pk, student=request.user).delete()
    messages.success(request, '✅ Timetable entry deleted.')
    return redirect('buggy:input')

@login_required
def analytics(request):
    all_entries = TimetableEntry.objects.all()
    # Build hour-based demand
    hour_demand = defaultdict(int)
    for entry in all_entries:
        start_h = entry.start_time.hour
        end_h = entry.end_time.hour
        for h in range(start_h, end_h):
            hour_demand[h] += 1

    hours_data = []
    max_demand = max(hour_demand.values()) if hour_demand else 1
    for h in range(7, 20):
        demand = hour_demand.get(h, 0)
        hours_data.append({
            'hour': f'{h:02d}:00',
            'demand': demand,
            'pct': round((demand / max_demand) * 100) if max_demand > 0 else 0,
            'buggies': max(1, demand // 5),
        })

    # Day-wise demand
    day_demand = all_entries.values('day_of_week').annotate(count=Count('id')).order_by('day_of_week')

    total_students = all_entries.values('student').distinct().count()
    peak_hours = [h for h in hours_data if h['demand'] == max_demand]

    return render(request, 'buggy/analytics.html', {
        'hours_data': hours_data,
        'day_demand': day_demand,
        'total_students': total_students,
        'max_demand': max_demand,
        'peak_hours': peak_hours,
    })
