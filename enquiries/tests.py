from django.test import TestCase
from django.urls import reverse


class EnquiriesViewTests(TestCase):
    def test_contact_page_renders(self):
        response = self.client.get(reverse('enquiries:contact'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'enquiries/contact.html')
        self.assertTemplateUsed(response, 'base.html')
