from django.urls import path
from . import views
app_name = 'wellness'
urlpatterns = [
    path('', views.submit_query, name='submit'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('history/', views.session_history, name='history'),
    path('query/<int:pk>/delete/', views.delete_query, name='delete_query'),
    path('session/<int:pk>/cancel/', views.cancel_session, name='cancel_session'),
    path('session/<int:pk>/edit/', views.edit_session, name='edit_session'),
]
