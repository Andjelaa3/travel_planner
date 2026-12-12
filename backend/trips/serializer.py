from unicodedata import category

from rest_framework import serializers
from .models import Trip, Activity, PackingItem, Expense
from django.db.models import Sum
from django.utils import timezone


class TripSerializer(serializers.ModelSerializer):
    duration_days = serializers.SerializerMethodField()
    packing_total = serializers.SerializerMethodField()
    packed_count = serializers.SerializerMethodField()
    total_spent = serializers.SerializerMethodField()
    remaining = serializers.SerializerMethodField()
    days_until = serializers.SerializerMethodField()
    flights_booked = serializers.SerializerMethodField()
    stay_booked = serializers.SerializerMethodField()

    class Meta:
        model = Trip
        fields = ['id', 'destination', 'start_date', 'end_date', 'budget', 'duration_days', 'packing_total',
                  'packed_count', 'total_spent', 'remaining', 'days_until', 'flights_booked', 'stay_booked']

    def validate(self, data):
        start = data.get('start_date')
        end = data.get('end_date')

        if self.instance:
            start = start or self.instance.start_date
            end = end or self.instance.end_date

        if start and end and end < start:
            raise serializers.ValidationError('End date must be after start date.')
        return data

    def get_duration_days(self, obj):
        return (obj.end_date - obj.start_date).days + 1

    def get_packing_total(self, obj):
        return obj.packing_items.count()

    def get_packed_count(self, obj):
        return obj.packing_items.filter(is_packed=True).count()

    def get_total_spent(self, obj):
        total = obj.expenses.aggregate(total=Sum('amount'))['total']
        return total or 0

    def get_remaining(self, obj):
        return obj.budget - self.get_total_spent(obj)

    def get_days_until(self, obj):
        return (obj.start_date - timezone.localdate()).days

    def get_flights_booked(self, obj):
        return obj.activities.filter(category='flight').exists()

    def get_stay_booked(self, obj):
        return obj.activities.filter(category='stay').exists()


class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = ['id', 'trip', 'category', 'date', 'time', 'title', 'location', 'cost']

    def validate_trip(self, trip):
        if trip.owner != self.context['request'].user:
            raise serializers.ValidationError('You can only add to your own trip')
        return trip


class PackingItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackingItem
        fields = ['id', 'trip', 'category', 'name', 'quantity', 'is_packed']

    def validate_trip(self, trip):
        if trip.owner != self.context['request'].user:
            raise serializers.ValidationError('You can only add to your own trip')
        return trip


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['id', 'trip', 'title', 'description', 'amount']

    def validate_trip(self, trip):
        if trip.owner != self.context['request'].user:
            raise serializers.ValidationError('You can only add to your own trip')
        return trip
