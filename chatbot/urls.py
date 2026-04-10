from django.urls import path
from . import views

app_name = 'chatbot'

urlpatterns = [
    path('', views.chat_view, name='chat'),
    path('api/', views.chat_api, name='api'),
    path('feedback/', views.feedback_api, name='feedback'),
    path('insights/', views.insights_view, name='insights'),
]
