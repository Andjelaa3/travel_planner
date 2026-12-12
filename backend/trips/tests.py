from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Trip, Activity, PackingItem, Expense

User = get_user_model()


class TripAPITests(APITestCase):

    def setUp(self):
        self.today = timezone.localdate()
        self.ana = User.objects.create_user(username='ana', password='Test!1234')
        self.marko = User.objects.create_user(username='marko', password='Test!1234')

        self.lisbon = Trip.objects.create(
            owner=self.ana, destination='Lisbon',
            start_date=self.today + timedelta(days=30),
            end_date=self.today + timedelta(days=35),
            budget=1000,
        )
        self.vienna = Trip.objects.create(
            owner=self.marko, destination='Vienna',
            start_date=self.today + timedelta(days=60),
            end_date=self.today + timedelta(days=65),
            budget=500,
        )



    def test_trips_require_login(self):
        response = self.client.get('/api/trips/')
        self.assertEqual(response.status_code, 401)

    def test_user_sees_only_own_trips(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get('/api/trips/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['destination'], 'Lisbon')

    def test_cannot_see_other_users_trip(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.vienna.id}/')
        self.assertEqual(response.status_code, 404)

    def test_create_trip_sets_owner_automatically(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/trips/', {
            'destination': 'Rome',
            'start_date': '2030-06-18',
            'end_date': '2030-06-25',
            'budget': 900,
        }, format='json')

        self.assertEqual(response.status_code, 201)
        trip = Trip.objects.get(id=response.data['id'])
        self.assertEqual(trip.owner, self.ana)



    def test_end_date_before_start_date_fails(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/trips/', {
            'destination': 'Paris',
            'start_date': '2030-05-20',
            'end_date': '2030-05-10',
            'budget': 800,
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_patch_only_budget_works(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.patch(f'/api/trips/{self.lisbon.id}/', {'budget': 1100}, format='json')
        self.assertEqual(response.status_code, 200)

    def test_patch_end_date_before_existing_start_fails(self):
        self.client.force_authenticate(user=self.ana)
        new_end = self.lisbon.start_date - timedelta(days=1)
        response = self.client.patch(f'/api/trips/{self.lisbon.id}/', {'end_date': str(new_end)}, format='json')
        self.assertEqual(response.status_code, 400)


    def test_duration_days(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')
        self.assertEqual(response.data['duration_days'], 6)

    def test_days_until(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')
        self.assertEqual(response.data['days_until'], 30)

    def test_packing_counts(self):
        PackingItem.objects.create(trip=self.lisbon, category='clothes', name='T-shirts', is_packed=True)
        PackingItem.objects.create(trip=self.lisbon, category='clothes', name='Jeans', is_packed=False)

        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')

        self.assertEqual(response.data['packing_total'], 2)
        self.assertEqual(response.data['packed_count'], 1)

    def test_total_spent_and_remaining(self):
        Expense.objects.create(trip=self.lisbon, title='Lunch', amount=Decimal('32.50'))
        Expense.objects.create(trip=self.lisbon, title='Museum', amount=Decimal('17.50'))

        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')

        self.assertEqual(response.data['total_spent'], Decimal('50.00'))
        self.assertEqual(response.data['remaining'], Decimal('950.00'))

    def test_total_spent_is_zero_without_expenses(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')
        self.assertEqual(response.data['total_spent'], 0)

    def test_flights_and_stay_booked(self):
        Activity.objects.create(
            trip=self.lisbon, category='flight', date=self.lisbon.start_date,
            time='09:00', title='Flight arrival', location='Lisbon Airport',
        )

        self.client.force_authenticate(user=self.ana)
        response = self.client.get(f'/api/trips/{self.lisbon.id}/')

        self.assertTrue(response.data['flights_booked'])
        self.assertFalse(response.data['stay_booked'])


    def test_status_upcoming_and_past(self):
        Trip.objects.create(
            owner=self.ana, destination='Berlin',
            start_date=self.today - timedelta(days=30),
            end_date=self.today - timedelta(days=25),
            budget=700,
        )
        self.client.force_authenticate(user=self.ana)

        upcoming = self.client.get('/api/trips/?status=upcoming')
        past = self.client.get('/api/trips/?status=past')

        self.assertEqual([t['destination'] for t in upcoming.data], ['Lisbon'])
        self.assertEqual([t['destination'] for t in past.data], ['Berlin'])

    def test_search_is_case_insensitive(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.get('/api/trips/?search=LIS')
        self.assertEqual(len(response.data), 1)


class ActivityAPITests(APITestCase):

    def setUp(self):
        self.ana = User.objects.create_user(username='ana', password='Test!1234')
        self.marko = User.objects.create_user(username='marko', password='Test!1234')
        self.lisbon = Trip.objects.create(
            owner=self.ana, destination='Lisbon',
            start_date='2030-01-10', end_date='2030-01-15', budget=1000,
        )
        Activity.objects.create(
            trip=self.lisbon, category='food', date='2030-01-10',
            time='12:30', title='Lunch', location='Time Out Market',
        )

    def test_other_user_cannot_see_activities(self):
        self.client.force_authenticate(user=self.marko)
        response = self.client.get('/api/activities/')
        self.assertEqual(len(response.data), 0)

    def test_cannot_add_activity_to_other_users_trip(self):
        self.client.force_authenticate(user=self.marko)
        response = self.client.post('/api/activities/', {
            'trip': self.lisbon.id,
            'category': 'food',
            'date': '2030-01-11',
            'time': '13:00',
            'title': 'Hacked!',
            'location': 'Somewhere',
        }, format='json')
        self.assertEqual(response.status_code, 400)

    def test_invalid_category_fails(self):
        self.client.force_authenticate(user=self.ana)
        response = self.client.post('/api/activities/', {
            'trip': self.lisbon.id,
            'category': 'pizza',
            'date': '2030-01-11',
            'time': '13:00',
            'title': 'Pizza',
            'location': 'Somewhere',
        }, format='json')
        self.assertEqual(response.status_code, 400)