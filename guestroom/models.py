from django.db import models
from django.conf import settings

class GuestRoom(models.Model):
    room_number = models.CharField(max_length=20)
    capacity = models.IntegerField(default=2)
    description = models.TextField(blank=True)
    amenities = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Room {self.room_number}"

class Booking(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='room_bookings')
    room = models.ForeignKey(GuestRoom, on_delete=models.CASCADE, related_name='bookings')
    guest_name = models.CharField(max_length=100)
    guest_details = models.TextField()
    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking {self.room} by {self.user.username} [{self.status}]"
