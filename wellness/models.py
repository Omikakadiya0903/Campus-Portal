from django.db import models
from django.conf import settings

class WellnessQuery(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('in_review', 'In Review'), ('resolved', 'Resolved')]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wellness_queries')
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    counsellor_response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Query by {self.student.username} [{self.status}]"

class CounsellingSession(models.Model):
    STATUS_CHOICES = [('requested', 'Requested'), ('confirmed', 'Confirmed'), ('completed', 'Completed'), ('cancelled', 'Cancelled')]
    SLOT_CHOICES = [('9:00-10:00', '9:00 - 10:00'), ('10:00-11:00', '10:00 - 11:00'),
                    ('11:00-12:00', '11:00 - 12:00'), ('14:00-15:00', '14:00 - 15:00'),
                    ('15:00-16:00', '15:00 - 16:00'), ('16:00-17:00', '16:00 - 17:00')]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='counselling_sessions')
    query = models.ForeignKey(WellnessQuery, on_delete=models.CASCADE, related_name='sessions', null=True, blank=True)
    preferred_date = models.DateField()
    preferred_slot = models.CharField(max_length=20, choices=SLOT_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='requested')
    counsellor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_sessions')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Session: {self.student.username} on {self.preferred_date}"
