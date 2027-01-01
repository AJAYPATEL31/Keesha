from django.db import models


class MortgageService(models.Model):
    CATEGORY_CHOICES = [
        ('FTB', 'First-Time Buyer'),
        ('REMORTGAGE', 'Remortgage'),
        ('BTL', 'Buy-to-Let'),
        ('PROTECTION', 'Protection'),
    ]

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, unique=True)
    short_description = models.TextField()
    highlight_point = models.CharField(max_length=150, help_text="e.g., Access to 90+ UK lenders")
    display_order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"
