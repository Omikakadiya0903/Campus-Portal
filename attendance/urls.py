from django.urls import path
from . import views
app_name = 'attendance'
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('input/', views.input_attendance, name='input'),
]
