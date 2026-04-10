from django.urls import path
from . import views
app_name = 'buggy'
urlpatterns = [
    path('', views.input_timetable, name='input'),
    path('edit/<int:pk>/', views.edit_entry, name='edit'),
    path('delete/<int:pk>/', views.delete_entry, name='delete'),
    path('analytics/', views.analytics, name='analytics'),
]
