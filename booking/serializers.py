from rest_framework import serializers

from devices.models import Device
from .models import Session


class SessionSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    device_name = serializers.CharField(source='device.name', read_only=True)

    class Meta:
        model = Session
        fields = [
            'id',
            'username',
            'device_name',
            'started_at',
            'expected_end_at',
            'ended_at',
            'rate_per_hour',
            'opening_balance',
            'total_cost',
            'status',
            'created_at',
        ]


class StartSessionSerializer(serializers.Serializer):
    device_id = serializers.IntegerField()

    def validate(self, attrs):
        request = self.context.get('request')
        user = request.user

        device = Device.objects.filter(id=attrs['device_id']).first()
        if not device:
            raise serializers.ValidationError({'device_id': 'Device not found.'})

        if device.status != 'available':
            raise serializers.ValidationError({'device_id': 'This device is not available.'})

        profile = user.profile

        if profile.wallet_balance <= 0:
            raise serializers.ValidationError({'wallet_balance': 'Insufficient wallet balance.'})

        attrs['user'] = user
        attrs['device'] = device
        return attrs

    def create(self, validated_data):
        session = Session.objects.create(
            user=validated_data['user'],
            device=validated_data['device'],
            status='active'
        )
        return session