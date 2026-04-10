from django.db import models
from django.conf import settings

class ProjectInterest(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='project_interests')
    course = models.CharField(max_length=100)
    interest_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} – {self.course}"
