from django.db import models
from django.conf import settings


class FAQEntry(models.Model):
    MODULE_CHOICES = [
        ('wellness', 'Wellness Centre'),
        ('pyqs', 'PYQs Portal'),
        ('attendance', 'Attendance'),
        ('buggy', 'Buggy Analytics'),
        ('guestroom', 'Guest Rooms'),
        ('canteen', 'Canteen'),
        ('helpgroup', 'Peer Learning'),
        ('partnerfi', 'Partner Finder'),
        ('projectext', 'Project Repository'),
        ('accounts', 'Accounts & Login'),
        ('general', 'General'),
    ]
    question = models.TextField(help_text="Natural language question or phrase (used for matching)")
    answer = models.TextField()
    module = models.CharField(max_length=30, choices=MODULE_CHOICES, default='general')
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='faq_entries'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "FAQ Entry"
        verbose_name_plural = "FAQ Entries"
        ordering = ['module', 'created_at']

    def __str__(self):
        return f"[{self.module}] {self.question[:60]}"


class ChatFeedback(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='chat_feedback'
    )
    user_input = models.TextField()
    bot_response = models.TextField()
    faq_entry = models.ForeignKey(
        FAQEntry, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='feedback'
    )
    confidence = models.FloatField(default=0.0)
    helpful = models.BooleanField()  # True = 👍, False = 👎
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        icon = "👍" if self.helpful else "👎"
        return f"{icon} {self.user.username}: {self.user_input[:40]}"
