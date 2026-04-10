from django.urls import path
from . import views
app_name = 'projectext'
urlpatterns = [
    path('', views.project_list, name='list'),
    path('upload/', views.upload_project, name='upload'),
    path('<int:pk>/', views.project_detail, name='detail'),
    path('<int:pk>/edit/', views.edit_project, name='edit'),
    path('<int:pk>/delete/', views.delete_project, name='delete'),
]
