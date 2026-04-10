from django.db import models
from django.conf import settings

class Canteen(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    opening_hours = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='canteen/', blank=True, null=True)

    def __str__(self):
        return self.name

class Feedback(models.Model):
    RATING_CHOICES = [(i, '⭐' * i) for i in range(1, 6)]
    canteen = models.ForeignKey(Canteen, on_delete=models.CASCADE, related_name='feedbacks')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    comment = models.TextField()
    rating = models.IntegerField(choices=RATING_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.canteen.name} – {self.rating}★ by {self.student}"
