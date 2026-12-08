from django.urls import path
from .views import (TripList, TripDetail,
                    ActivityList, ActivityDetail, TripActivityList,
                    PackingItemList, PackingItemDetail, TripPackingList,
                    ExpenseList,ExpenseDetail,TripExpenseList)

urlpatterns = [
    path('trips/', TripList.as_view()),
    path('trips/<int:pk>/', TripDetail.as_view()),
    path('activities/', ActivityList.as_view()),
    path('activities/<int:pk>/', ActivityDetail.as_view()),
    path('trips/<int:pk>/activities/', TripActivityList.as_view()),
    path('packing-items/', PackingItemList.as_view()),
    path('packing-items/<int:pk>/', PackingItemDetail.as_view()),
    path('trips/<int:pk>/packing-items/', TripPackingList.as_view()),
    path('expenses/', ExpenseList.as_view()),
    path('expenses/<int:pk>/', ExpenseDetail.as_view()),
    path('trips/<int:pk>/expenses/', TripExpenseList.as_view()),
]
