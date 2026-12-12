from re import search

from django.utils import timezone
from rest_framework import generics
from .models import Trip, Activity, PackingItem, Expense
from .serializer import TripSerializer, ActivitySerializer, PackingItemSerializer, ExpenseSerializer


class TripList(generics.ListCreateAPIView):
    serializer_class = TripSerializer

    def get_queryset(self):
        trips = Trip.objects.filter(owner=self.request.user)
        status = self.request.query_params.get('status')
        today = timezone.localdate()
        if status == 'upcoming':
            trips = trips.filter(end_date__gte=today)
        elif status == 'past':
            trips = trips.filter(end_date__lt=today)

        search = self.request.query_params.get('search')
        if search:
            trips = trips.filter(destination__icontains=search)

        return trips

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TripDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TripSerializer

    def get_queryset(self):
        return Trip.objects.filter(owner=self.request.user)


class ActivityList(generics.ListCreateAPIView):
    serializer_class = ActivitySerializer

    def get_queryset(self):
        return Activity.objects.filter(trip__owner=self.request.user)


class ActivityDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ActivitySerializer

    def get_queryset(self):
        return Activity.objects.filter(trip__owner=self.request.user)


class TripActivityList(generics.ListAPIView):
    serializer_class = ActivitySerializer

    def get_queryset(self):
        return Activity.objects.filter(trip=self.kwargs['pk'], trip__owner=self.request.user)


class PackingItemList(generics.ListCreateAPIView):
    serializer_class = PackingItemSerializer

    def get_queryset(self):
        return Activity.objects.filter(trip__owner=self.request.user)


class PackingItemDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PackingItemSerializer

    def get_queryset(self):
        return Activity.objects.filter(trip__owner=self.request.user)


class TripPackingList(generics.ListAPIView):
    serializer_class = PackingItemSerializer

    def get_queryset(self):
        return PackingItem.objects.filter(trip=self.kwargs['pk'], trip__owner=self.request.user)


class ExpenseList(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(trip__owner=self.request.user)


class ExpenseDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(trip__owner=self.request.user)


class TripExpenseList(generics.ListAPIView):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(trip=self.kwargs['pk'], trip__owner=self.request.user)
