from django.contrib import admin
from .models import MortgageService


@admin.register(MortgageService)
class MortgageServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'display_order')
    ordering = ('display_order',)
