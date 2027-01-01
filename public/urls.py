from django.urls import path
from .views import about_view, health_check, home_view

urlpatterns = [
    path('', home_view, name='home'),
    path('about/', about_view, name='about'),
    path('api/v1/health/', health_check, name='health_check'),
]
