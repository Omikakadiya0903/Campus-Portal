from django.urls import path
from . import views
app_name = 'pyqs'
urlpatterns = [
    path('', views.paper_list, name='list'),
    path('upload/', views.upload, name='upload'),
    path('<int:pk>/edit/', views.edit_paper, name='edit'),
    path('<int:pk>/delete/', views.delete_paper, name='delete'),
]
