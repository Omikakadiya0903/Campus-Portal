from django.db import models
from django.conf import settings

class AttendanceRecord(models.Model):
    STATUS_CHOICES = [('present', 'Present'), ('absent', 'Absent')]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attendance_records')
    course = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'course', 'date')

    def __str__(self):
        return f"{self.student.username} – {self.course} – {self.date} – {self.status}"


class CourseCriteria(models.Model):
    """Stores the specific minimum attendance percentage requirement for a course."""
    course = models.CharField(max_length=100, unique=True, help_text="Exact course name (e.g. CS101)")
    min_attendance_pct = models.IntegerField(default=75, help_text="Minimum % required (e.g. 75)")

    class Meta:
        verbose_name_plural = "Course Criteria"

    def __str__(self):
        return f"{self.course} (Min: {self.min_attendance_pct}%)"
