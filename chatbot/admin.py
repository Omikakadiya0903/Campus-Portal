from django.contrib import admin
from .models import FAQEntry, ChatFeedback


@admin.register(FAQEntry)
class FAQEntryAdmin(admin.ModelAdmin):
    list_display = ('module', 'question_short', 'is_active', 'created_at')
    list_filter = ('module', 'is_active')
    search_fields = ('question', 'answer')
    list_editable = ('is_active',)

    def question_short(self, obj):
        return obj.question[:80]
    question_short.short_description = 'Question'


@admin.register(ChatFeedback)
class ChatFeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'helpful', 'confidence_pct', 'user_input_short', 'timestamp')
    list_filter = ('helpful',)
    search_fields = ('user_input', 'bot_response')
    readonly_fields = ('user', 'user_input', 'bot_response', 'faq_entry', 'confidence', 'helpful', 'timestamp')

    def user_input_short(self, obj):
        return obj.user_input[:60]
    user_input_short.short_description = 'User Input'

    def confidence_pct(self, obj):
        return f"{round(obj.confidence * 100, 1)}%"
    confidence_pct.short_description = 'Confidence'
