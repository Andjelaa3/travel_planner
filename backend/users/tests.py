from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

User = get_user_model()


class RegisterTests(APITestCase):

    def test_register_success(self):
        response = self.client.post('/api/register/', {
            'username': 'ana',
            'email': 'ana@mail.com',
            'password': 'Putuj3m!Lisabon',
            'password2': 'Putuj3m!Lisabon',
        }, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertNotIn('password', response.data)   # lozinka se nikad ne vraća 🙈
        user = User.objects.get(username='ana')
        self.assertTrue(user.check_password('Putuj3m!Lisabon'))   # samlevena, a tačna 🍔

    def test_register_passwords_do_not_match(self):
        response = self.client.post('/api/register/', {
            'username': 'ana',
            'email': 'ana@mail.com',
            'password': 'Putuj3m!Lisabon',
            'password2': 'NestoDrugo!123',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_register_weak_password(self):
        response = self.client.post('/api/register/', {
            'username': 'ana',
            'email': 'ana@mail.com',
            'password': '123',
            'password2': '123',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_register_duplicate_email(self):
        User.objects.create_user(username='postoji', email='ana@mail.com', password='Test!1234')
        response = self.client.post('/api/register/', {
            'username': 'ana',
            'email': 'ANA@mail.com',
            'password': 'Putuj3m!Lisabon',
            'password2': 'Putuj3m!Lisabon',
        }, format='json')
        self.assertEqual(response.status_code, 400)


class AccountTests(APITestCase):

    def setUp(self):
        self.ana = User.objects.create_user(username='ana', email='ana@mail.com', password='Stara!Lozinka1')

    def test_login_returns_token(self):
        response = self.client.post('/api/login/', {
            'username': 'ana',
            'password': 'Stara!Lozinka1',
        }, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.data)

    def test_login_wrong_password(self):
        response = self.client.post('/api/login/', {
            'username': 'ana',
            'password': 'pogresna',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_me_returns_current_user(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get('/api/me/')
        self.assertEqual(response.data['username'], 'ana')

    def test_username_cannot_be_changed(self):
        self.client.force_authenticate(user=self.ana)
        self.client.patch('/api/me/', {'username': 'hakerka'}, format='json')
        self.ana.refresh_from_db()
        self.assertEqual(self.ana.username, 'ana')

    def test_change_password(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/me/password/', {
            'old_password': 'Stara!Lozinka1',
            'new_password': 'Nova!Lozinka2027',
            'new_password2': 'Nova!Lozinka2027',
        }, format='json')

        self.assertEqual(response.status_code, 200)
        self.ana.refresh_from_db()
        self.assertTrue(self.ana.check_password('Nova!Lozinka2027'))

    def test_change_password_wrong_old_password(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/me/password/', {
            'old_password': 'pogresna',
            'new_password': 'Nova!Lozinka2027',
            'new_password2': 'Nova!Lozinka2027',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_logout_deletes_token(self):
        token = Token.objects.create(user=self.ana)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        response = self.client.post('/api/logout/')

        self.assertEqual(response.status_code, 204)
        self.assertFalse(Token.objects.filter(user=self.ana).exists())