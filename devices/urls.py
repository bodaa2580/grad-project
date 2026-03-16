from django.urls import path
from .views import AvailableDeviceListView

urlpatterns = [
    path('available/', AvailableDeviceListView.as_view(), name='available-devices'),
]