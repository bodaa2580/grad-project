from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Device
from .serializers import DeviceSerializer


class AvailableDeviceListView(generics.ListAPIView):
    serializer_class = DeviceSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Device.objects.filter(status='available').order_by('name')