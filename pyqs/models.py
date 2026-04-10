from django.db import models
from django.conf import settings

class QuestionPaper(models.Model):
    PROGRAM_CHOICES = [('BTech', 'BTech'), ('MTech', 'MTech')]
    SEMESTER_CHOICES = [(str(i), f'Semester {i}') for i in range(1, 9)]
    
    program = models.CharField(max_length=10, choices=PROGRAM_CHOICES, default='BTech')
    course = models.CharField(max_length=100, verbose_name="Course ID")
    subject = models.CharField(max_length=100)
    semester = models.CharField(max_length=5, choices=SEMESTER_CHOICES)
    year = models.IntegerField()
    file = models.FileField(upload_to='pyqs/')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.program}] {self.course} - {self.subject} – Sem {self.semester} ({self.year})"
