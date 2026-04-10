from django.contrib import admin
from .models import Canteen, Feedback

@admin.register(Canteen)
class CanteenAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'opening_hours')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('canteen', 'student', 'rating', 'created_at')
