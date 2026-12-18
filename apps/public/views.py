from django.shortcuts import render
from .models import MortgageService

def home_view(request):
    services = MortgageService.objects.all()
    return render(request, 'public/home.html', {'services': services})

def about_view(request):
    return render(request, 'public/about.html')