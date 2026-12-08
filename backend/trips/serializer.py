from rest_framework import serializers
from .models import Trip, Activity, PackingItem, Expense



class TripSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        fields = ['id','destination', 'start_date','end_date','budget', ]

class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = ['id','trip','category','date','time','title','location','cost']


class PackingItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackingItem
        fields = ['id','trip','category','name','quantity','is_packed']

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['id','trip','title','description','amount']