from django.urls import path
from . import views
app_name = 'canteen'
urlpatterns = [
    path('', views.canteen_list, name='list'),
    path('<int:pk>/', views.canteen_detail, name='detail'),
]
