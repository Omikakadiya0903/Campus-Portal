from django.contrib import admin
from .models import GuestRoom, Booking

@admin.register(GuestRoom)
class GuestRoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'capacity', 'amenities')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('room', 'user', 'guest_name', 'check_in', 'check_out', 'status')
