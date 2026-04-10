from django.contrib import admin
from .models import WellnessQuery, CounsellingSession

@admin.register(WellnessQuery)
class WellnessQueryAdmin(admin.ModelAdmin):
    list_display = ('student', 'status', 'created_at')

@admin.register(CounsellingSession)
class CounsellingSessionAdmin(admin.ModelAdmin):
    list_display = ('student', 'preferred_date', 'preferred_slot', 'status')
