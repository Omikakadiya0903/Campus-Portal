from django.urls import path
from . import views
app_name = 'guestroom'
urlpatterns = [
    path('', views.availability, name='availability'),
    path('book/<int:pk>/', views.book_room, name='book'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('room/add/', views.add_room, name='add_room'),
    path('room/<int:pk>/delete/', views.delete_room, name='delete_room'),
]
