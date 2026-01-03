from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from activities.models import ActivityType

User = get_user_model()


class ActivityCreateTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='auser', password='password')
        self.client.login(username='auser', password='password')

    def test_redirect_to_type_create_when_no_types(self):
        # Ensure user has no activity types
        ActivityType.objects.filter(user=self.user).delete()
        resp = self.client.get(reverse('activities:create'))
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.url, reverse('activities:type_create'))

    def test_create_page_loads_when_types_exist(self):
        ActivityType.objects.create(user=self.user, name='نمونه')
        resp = self.client.get(reverse('activities:create'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'افزودن فعالیت جدید')
