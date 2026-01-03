from django.test import TestCase, Client
from django.urls import reverse


class HomePageTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_mehdi_message_anchor_for_anonymous(self):
        """Home page should include a clickable Mehdi message anchor that points to login for anonymous users"""
        url = reverse('dashboard:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="mehdiMessage"')
        # Ensure anonymous href points to login with next
        self.assertRegex(response.content.decode(), r'href="/accounts/login/\?next=/dashboard/"')
        # Ensure the auth flag is present and false for anonymous
        self.assertContains(response, 'LIFEOS_IS_AUTH = false')

    def test_shahab_message_anchor_for_anonymous(self):
        """Home page should include a clickable Shahab message anchor that points to login for anonymous users"""
        url = reverse('dashboard:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="shahabMessage"')
        self.assertRegex(response.content.decode(), r'href="/accounts/login/\?next=/dashboard/"')
        self.assertContains(response, 'LIFEOS_IS_AUTH = false')

    def test_shahab_anchor_for_authenticated_user_points_to_dashboard(self):
        """When logged in, Shahab anchor should point to /dashboard/ (so JS will do partial inject)"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.create_user(username='tester_shahab', password='password')
        self.client.login(username='tester_shahab', password='password')
        url = reverse('dashboard:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertRegex(response.content.decode(), r'href="/dashboard/"')

    def test_mehdi_anchor_for_authenticated_user_points_to_dashboard(self):
        """When logged in, Mehdi anchor should point to /dashboard/ (so JS will do partial inject)"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.create_user(username='tester', password='password')
        self.client.login(username='tester', password='password')
        url = reverse('dashboard:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertRegex(response.content.decode(), r'href="/dashboard/"')

    def test_dashboard_redirects_anonymous_to_login(self):
        """Requesting the dashboard index as anonymous should redirect to login with next param"""
        index_url = reverse('dashboard:index')
        response = self.client.get(index_url)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response['Location'])
        self.assertIn('next=' , response['Location'])

    def test_family_panel_not_present_when_removed(self):
        """The family panel should not exist now that it was removed from templates"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.create_user(username='famtester', password='password')
        self.client.login(username='famtester', password='password')
        index_url = reverse('dashboard:index')
        response = self.client.get(index_url)
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'id="familyOverlay"')
        self.assertNotContains(response, 'id="familyPanel"')

    def test_index_partial_contains_games(self):
        """The dashboard partial should include games links"""
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.create_user(username='parttester', password='password')
        self.client.login(username='parttester', password='password')
        response = self.client.get(reverse('dashboard:index') + '?ajax=1')
        self.assertEqual(response.status_code, 200)
        # check for game links
        self.assertIn('/games/play/memory', response.content.decode())
        self.assertIn('/games/play/math', response.content.decode())
        self.assertIn('/games/play/word', response.content.decode())
        self.assertIn('/games/play/puzzle', response.content.decode())
        self.assertIn('/games/play/focus', response.content.decode())

