from django.urls import path
from .views import calculator_view, mortgage_options_view

app_name = 'mortgages'

urlpatterns = [
    path('', mortgage_options_view, name='options'),
    path('calculator/', calculator_view, name='calculator'),
]
