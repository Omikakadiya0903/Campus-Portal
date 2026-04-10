from django.urls import path
from . import views
app_name = 'helpgroup'
urlpatterns = [
    path('', views.post_list, name='list'),
    path('create/', views.create_post, name='create'),
    path('<int:pk>/', views.post_detail, name='detail'),
]
