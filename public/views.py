from django.http import JsonResponse
from django.shortcuts import render
from .models import MortgageService


def health_check(request):
    return JsonResponse({"status": "ok"})


def home_view(request):
    services = MortgageService.objects.all()
    return render(request, 'public/home.html', {'services': services})


def about_view(request):
    return render(request, 'public/about.html')
