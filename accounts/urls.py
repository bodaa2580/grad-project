from django.urls import path
from .views import RegisterView, LoginView, MyProfileView, TopUpView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('me/', MyProfileView.as_view(), name='my-profile'),
    path('topup/', TopUpView.as_view(), name='topup'),
]