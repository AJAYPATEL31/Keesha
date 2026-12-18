from django.http import JsonResponse
from django.shortcuts import render

def health_check(request):
    return JsonResponse({"status": "ok"})

def base_test_view(request):
    return render(request, 'base.html')