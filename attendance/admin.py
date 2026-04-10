from django.contrib import admin
from .models import AttendanceRecord, CourseCriteria

@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'date', 'status')
    list_filter = ('course', 'status', 'date')
    search_fields = ('student__username', 'student__first_name', 'course')

@admin.register(CourseCriteria)
class CourseCriteriaAdmin(admin.ModelAdmin):
    list_display = ('course', 'min_attendance_pct')
    list_editable = ('min_attendance_pct',)
    search_fields = ('course',)
