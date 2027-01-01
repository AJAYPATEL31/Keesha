from django.test import TestCase
from django.urls import reverse

from .models import MortgageService


class MortgageServiceModelTests(TestCase):
    def test_str_and_ordering(self):
        second = MortgageService.objects.create(
            title='Remortgage & Rate Switching',
            category='REMORTGAGE',
            short_description='Review upcoming deal expiries.',
            highlight_point='Whole-of-market rate comparisons',
            display_order=2,
        )
        first = MortgageService.objects.create(
            title='First-Time Buyer Mortgages',
            category='FTB',
            short_description='Step-by-step guidance.',
            highlight_point='Access to 90+ UK lenders',
            display_order=1,
        )
        self.assertEqual(str(first), 'First-Time Buyer Mortgages (First-Time Buyer)')
        self.assertEqual(list(MortgageService.objects.all()), [first, second])


class PublicViewTests(TestCase):
    def setUp(self):
        MortgageService.objects.create(
            title='First-Time Buyer Mortgages',
            category='FTB',
            short_description='Guidance for first-time UK buyers.',
            highlight_point='Access to 90+ UK lenders',
            display_order=1,
        )

    def test_health_check_returns_ok(self):
        response = self.client.get(reverse('health_check'))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {'status': 'ok'})

    def test_home_page_renders_with_layout_and_links(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'public/home.html')
        self.assertTemplateUsed(response, 'base.html')
        self.assertContains(response, 'Clear UK Mortgage Pathways')
        self.assertContains(response, 'First-Time Buyer Mortgages')
        self.assertContains(
            response,
            'Your home may be repossessed if you do not keep up repayments on your mortgage.',
        )
        self.assertContains(response, reverse('mortgages:options'))
        self.assertContains(response, reverse('mortgages:calculator'))
        self.assertContains(response, reverse('consultations:book'))
        self.assertContains(response, reverse('enquiries:contact'))

    def test_about_page_renders_credentials_and_disclosures(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'public/about.html')
        self.assertTemplateUsed(response, 'base.html')
        self.assertContains(response, 'CeMAP 1, 2 &amp; 3')
        self.assertContains(response, 'Financial Conduct Authority')
        self.assertContains(response, 'Professional Indemnity Insurance')
