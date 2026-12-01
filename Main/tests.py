from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Category, Contact, Product


@override_settings(
    DEBUG=True,
    SECURE_SSL_REDIRECT=False,
    STORAGES={
        'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
        'staticfiles': {'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'},
    },
)
class TurakurganZavodTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo_data')

    def test_seed_demo_data_counts_and_idempotency(self):
        self.assertEqual(Category.objects.count(), 4)
        self.assertEqual(Product.objects.count(), 57)
        # Running again should be a no-op
        call_command('seed_demo_data')
        self.assertEqual(Product.objects.count(), 57)

    def test_all_primary_pages_return_200(self):
        first_product = Product.objects.first()
        for url in [
            reverse('index'),
            reverse('catalog'),
            reverse('product-detail', kwargs={'pk': first_product.pk}),
            reverse('gallery'),
            reverse('about'),
            reverse('developers'),
            reverse('contact'),
            reverse('health'),
        ]:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f'Failed on {url}')

    def test_legacy_routes_redirect(self):
        for old_path in ['/projects/', '/services/', '/programmers/', '/blogs/full/']:
            resp = self.client.get(old_path)
            self.assertEqual(resp.status_code, 302)

    def test_multilingual_switching_en_default_ru_uz(self):
        # Default is English
        resp_en = self.client.get(reverse('index'))
        self.assertContains(resp_en, 'Core Product Divisions')

        # Switch to Russian
        self.client.get(reverse('set-language', kwargs={'lang': 'ru'}))
        resp_ru = self.client.get(reverse('index'))
        self.assertContains(resp_ru, 'Основные разделы продукции')

        # Switch to Uzbek
        self.client.get(reverse('set-language', kwargs={'lang': 'uz'}))
        resp_uz = self.client.get(reverse('index'))
        self.assertContains(resp_uz, 'Ommabop sanoat detallari')

    def test_catalog_search_and_category_filter(self):
        resp_search = self.client.get(reverse('catalog'), {'q': '1205-73'})
        self.assertEqual(resp_search.status_code, 200)
        self.assertContains(resp_search, 'Railway Wagon Brake Shoe')

        resp_cat = self.client.get(reverse('catalog'), {'category': 'excavator-buckets'})
        self.assertEqual(resp_cat.status_code, 200)
        self.assertContains(resp_cat, 'Standard Excavator Bucket')

        resp_cat_p2 = self.client.get(reverse('catalog'), {'category': 'excavator-buckets', 'page': 2})
        self.assertEqual(resp_cat_p2.status_code, 200)
        self.assertContains(resp_cat_p2, 'Excavator Quick Coupler')

    def test_ajax_contact_submission_and_validation(self):
        # Missing fields -> 400 JSON
        bad_resp = self.client.post(
            reverse('add-contact'),
            {'name': 'Only Name'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(bad_resp.status_code, 400)

        # Valid inquiry with product reference
        product = Product.objects.first()
        ok_resp = self.client.post(
            reverse('add-contact'),
            {
                'name': 'Alexey Petrov',
                'phone_number': '+998 90 123 45 67',
                'subject': 'Quote for brake shoes',
                'message': 'Need 500 units delivered to Tashkent.',
                'product_id': str(product.pk),
            },
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(ok_resp.status_code, 200)
        self.assertTrue(ok_resp.json()['ok'])
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Contact.objects.first().product, product)

    def test_honeypot_silently_drops_spam(self):
        resp = self.client.post(
            reverse('add-contact'),
            {
                'name': 'Bot',
                'phone_number': '123',
                'subject': 'Spam',
                'message': 'Buy now',
                'website': 'https://spam.example',
            },
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Contact.objects.count(), 0)

    def test_developers_page_has_github_links(self):
        resp = self.client.get(reverse('developers'))
        self.assertContains(resp, 'https://github.com/OdilbekDeveloper')
        self.assertContains(resp, 'https://github.com/Khumoyunm1rzo01/')
