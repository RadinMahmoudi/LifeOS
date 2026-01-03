from django.test import TestCase, override_settings, Client
from django.urls import reverse


class RegistrationToggleTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_registration_disabled_returns_404(self):
        with override_settings(ALLOW_REGISTRATION=False):
            response = self.client.get(reverse('accounts:register'))
            self.assertEqual(response.status_code, 404)

    def test_registration_enabled_renders_form(self):
        with override_settings(ALLOW_REGISTRATION=True):
            response = self.client.get(reverse('accounts:register'))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, '<form')


class DefaultTypesSignalTests(TestCase):
    def test_defaults_created_on_user_creation(self):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.create_user(username='siguser', password='password')
        # After creation, signals should have added defaults
        self.assertGreaterEqual(user.activity_types.count(), 5)
        self.assertGreaterEqual(user.note_categories.count(), 5)
