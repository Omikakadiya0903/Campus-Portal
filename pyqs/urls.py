from django.urls import path
from . import views
app_name = 'pyqs'
urlpatterns = [
    path('', views.paper_list, name='list'),
    path('upload/', views.upload, name='upload'),
]
