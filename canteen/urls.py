from django.urls import path
from . import views
app_name = 'canteen'
urlpatterns = [
    path('', views.canteen_list, name='list'),
    path('<int:pk>/', views.canteen_detail, name='detail'),
    path('add/', views.add_canteen, name='add'),
    path('<int:pk>/edit/', views.edit_canteen, name='edit'),
    path('<int:pk>/delete/', views.delete_canteen, name='delete'),
]
