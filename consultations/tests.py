from django.test import TestCase
from django.urls import reverse


class ConsultationsViewTests(TestCase):
    def test_book_consultation_page_renders(self):
        response = self.client.get(reverse('consultations:book'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'consultations/book.html')
        self.assertTemplateUsed(response, 'base.html')
