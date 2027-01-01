from django.test import TestCase
from django.urls import reverse

from public.models import MortgageService


class MortgagesViewTests(TestCase):
    def test_mortgage_options_page_renders(self):
        MortgageService.objects.create(
            title='Buy-to-Let Property Finance',
            category='BTL',
            short_description='Lending for landlords.',
            highlight_point='Specialist portfolio underwriting',
            display_order=1,
        )
        response = self.client.get(reverse('mortgages:options'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'mortgages/options.html')
        self.assertTemplateUsed(response, 'base.html')
        self.assertContains(response, 'Buy-to-Let Property Finance')

    def test_calculator_page_renders(self):
        response = self.client.get(reverse('mortgages:calculator'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'mortgages/calculator.html')
        self.assertTemplateUsed(response, 'base.html')
