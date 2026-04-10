from django.urls import path
from . import views
app_name = 'buggy'
urlpatterns = [
    path('', views.input_timetable, name='input'),
    path('delete/<int:pk>/', views.delete_entry, name='delete'),
    path('analytics/', views.analytics, name='analytics'),
]
