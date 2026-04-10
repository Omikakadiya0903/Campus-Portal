from django.urls import path
from . import views
app_name = 'helpgroup'
urlpatterns = [
    path('', views.post_list, name='list'),
    path('create/', views.create_post, name='create'),
    path('<int:pk>/', views.post_detail, name='detail'),
    path('<int:pk>/edit/', views.edit_post, name='edit'),
    path('<int:pk>/delete/', views.delete_post, name='delete'),
    path('reply/<int:pk>/edit/', views.edit_reply, name='edit_reply'),
    path('reply/<int:pk>/delete/', views.delete_reply, name='delete_reply'),
]
