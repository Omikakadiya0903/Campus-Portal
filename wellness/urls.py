from django.urls import path
from . import views
app_name = 'wellness'
urlpatterns = [
    path('', views.submit_query, name='submit'),
    path('counsellor/', views.counsellor_dashboard, name='counsellor_dashboard'),
    path('history/', views.session_history, name='history'),
]
