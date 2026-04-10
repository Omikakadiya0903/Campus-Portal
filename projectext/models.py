from django.db import models
from django.conf import settings

class Project(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    domain = models.CharField(max_length=100)
    description = models.TextField()
    file = models.FileField(upload_to='projects/', blank=True, null=True)
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
