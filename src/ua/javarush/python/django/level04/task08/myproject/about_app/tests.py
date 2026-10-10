from django.test import TestCase
from django.urls import reverse


class AboutPageTests(TestCase):
    def test_about_page_status_code(self):
        # Check that the page is available
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)

    def test_about_page_context(self):
        # Check that the context contains the correct data
        response = self.client.get(reverse('about'))
        self.assertEqual(response.context['company_name'], "Tech Co.")
        self.assertEqual(response.context['company_description'], "Leading innovator in tech solutions.")