from rest_framework import generics
from .models import Trip, Activity, PackingItem, Expense
from .serializer import TripSerializer, ActivitySerializer, PackingItemSerializer, ExpenseSerializer


class TripList(generics.ListCreateAPIView):
    serializer_class = TripSerializer

    def get_queryset(self):
        return Trip.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TripDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TripSerializer

    def get_queryset(self):
        return Trip.objects.filter(owner=self.request.user)


class ActivityList(generics.ListCreateAPIView):
    queryset = Activity.objects.all()
    serializer_class = ActivitySerializer


class ActivityDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Activity.objects.all()
    serializer_class = ActivitySerializer


class TripActivityList(generics.ListAPIView):
    serializer_class = ActivitySerializer

    def get_queryset(self):
        return Activity.objects.filter(trip=self.kwargs['pk'])


class PackingItemList(generics.ListCreateAPIView):
    queryset = PackingItem.objects.all()
    serializer_class = PackingItemSerializer


class PackingItemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = PackingItem.objects.all()
    serializer_class = PackingItemSerializer


class TripPackingList(generics.ListAPIView):
    serializer_class = PackingItemSerializer

    def get_queryset(self):
        return PackingItem.objects.filter(trip=self.kwargs['pk'])


class ExpenseList(generics.ListCreateAPIView):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer


class ExpenseDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer


class TripExpenseList(generics.ListAPIView):
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(trip=self.kwargs['pk'])
