from django.shortcuts import render
from public.models import MortgageService


def mortgage_options_view(request):
    services = MortgageService.objects.all()
    return render(request, 'mortgages/options.html', {'services': services})


def calculator_view(request):
    return render(request, 'mortgages/calculator.html')
