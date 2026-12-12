from django.urls import path
from .views import RegisterView, MeView, ChangePasswordView, LogoutView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('me/', MeView.as_view()),
    path('me/password/', ChangePasswordView.as_view()),
    path('logout/', LogoutView.as_view()),
]
