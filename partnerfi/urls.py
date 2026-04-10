from django.urls import path
from . import views
app_name = 'partnerfi'
urlpatterns = [
    path('', views.search_partners, name='search'),
    path('post/', views.post_interest, name='post'),
]
