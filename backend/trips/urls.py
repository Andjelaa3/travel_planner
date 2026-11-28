from django.urls import path
from .views import TripList
urlpatterns = [
    path('trips/', TripList.as_view()),
]