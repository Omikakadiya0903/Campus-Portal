from django.urls import path
from . import views
app_name = 'partnerfi'
urlpatterns = [
    path('', views.search_partners, name='search'),
    path('post/', views.post_interest, name='post'),
    path('<int:pk>/edit/', views.edit_interest, name='edit'),
    path('<int:pk>/delete/', views.delete_interest, name='delete'),
    path('<int:pk>/toggle/', views.toggle_status, name='toggle_status'),
    path('<int:pk>/request/', views.send_request, name='send_request'),
    path('req/<int:req_id>/accept/', views.accept_request, name='accept_request'),
    path('req/<int:req_id>/reject/', views.reject_request, name='reject_request'),
]
