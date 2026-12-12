from django.db import models
from django.conf import settings


# Create your models here.
class Trip(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='trips')
    destination = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ['start_date']

    def __str__(self):
        return self.destination

class Activity(models.Model):

    class Category(models.TextChoices):
        FLIGHT = 'flight', 'FLIGHT'
        FOOD = 'food', 'FOOD'
        STAY = 'stay', 'STAY'
        TRANSFER = 'transfer', 'TRANSFER'
        SIGHTSEEING = 'sightseeing', 'SIGHTSEEING'
        OTHER = 'other', 'OTHER'

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='activities')
    category = models.CharField(choices=Category.choices,max_length=20)
    date = models.DateField()
    time = models.TimeField()
    title = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
      verbose_name_plural = 'activities'
      ordering =['date','time']

    def __str__(self):
        return self.title


class PackingItem(models.Model):

    class Category(models.TextChoices):
        DOCUMENTS = 'documents', 'DOCUMENTS'
        CLOTHES = 'clothes', 'CLOTHES'
        ELECTRONICS = 'electronics', 'ELECTRONICS'
        TOILETRIES = 'toiletries', 'TOILETRIES'

    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='packing_items')
    name=models.CharField(max_length=100)
    category = models.CharField(choices=Category.choices,max_length=20)
    quantity = models.PositiveIntegerField(default=1)
    is_packed=models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = 'packing items'

    def __str__(self):
        return self.name


class Expense(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='expenses')
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=200, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name_plural = 'expenses'

    def __str__(self):
        return self.title
