from django.urls import path
from .views import TripList, TripDetail, ActivityList,ActivityDetail
urlpatterns = [
    path('trips/', TripList.as_view()),
path('trips/<int:pk>/', TripDetail.as_view()),
path('activities/',ActivityList.as_view()),
    path('activities/<int:pk>/', ActivityDetail.as_view()),
]