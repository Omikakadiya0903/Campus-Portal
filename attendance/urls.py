from django.urls import path
from . import views
app_name = 'attendance'
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('risk/', views.risk_dashboard, name='risk_dashboard'),
    path('input/', views.input_attendance, name='input'),
    path('<int:pk>/edit/', views.edit_record, name='edit'),
    path('<int:pk>/delete/', views.delete_record, name='delete'),
    path('course/<str:course_name>/edit/', views.edit_course, name='edit_course'),
    path('course/<str:course_name>/delete/', views.delete_course, name='delete_course'),
]
