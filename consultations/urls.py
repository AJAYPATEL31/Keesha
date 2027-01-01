from django.urls import path
from .views import book_consultation_view

app_name = 'consultations'

urlpatterns = [
    path('book/', book_consultation_view, name='book'),
]
