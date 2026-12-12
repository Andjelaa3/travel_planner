from urllib import response

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from .models import Trip
User = get_user_model()


class TripAPITests(APITestCase):
    def test_trips_require_login(self):
        response = self.client.get('/api/trips/')
        self.assertEqual(response.status_code, 401)

    def setUp(self):
        self.ana = User.objects.create(username='ana', password='Test!1234')
        self.marko = User.objects.create_user(username='marko', password='Test!1234')

    def test_user_sees_only_own_trips(self):
        Trip.objects.create(owner=self.ana, destination='Lisbon',
                            start_date='2027-01-10', end_date='2027-01-15', budget=1000)
        Trip.objects.create(owner=self.marko, destination='Vienna',
                            start_date='2027-02-10', end_date='2027-02-15', budget=500)
        self.client.force_authenticate(user=self.ana)
        response = self.client.get('/api/trips/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['destination'], 'Lisbon')

    def test_end_date_before_start_date_fails(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/trips/', {
            'destination': 'Paris',
            'start_date': '2027-05-20',
            'end_date': '2027-05-10',
            'budget': 800,
        }, format='json')

        self.assertEqual(response.status_code, 400)
