from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework.authtoken.models import Token

from .models import Profile
from payments.models import Payment


class RegisterSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'phone']

    def create(self, validated_data):
        phone = validated_data.pop('phone')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        profile, created = Profile.objects.get_or_create(user=user)
        profile.phone = phone
        profile.role = 'customer'
        profile.save()

        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        user = authenticate(username=username, password=password)

        if not user:
            raise serializers.ValidationError("Invalid username or password.")

        token, created = Token.objects.get_or_create(user=user)
        profile, created = Profile.objects.get_or_create(user=user)

        return {
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
            'email': user.email,
            'role': profile.role,
            'wallet_balance': profile.wallet_balance,
            'phone': profile.phone,
        }


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Profile
        fields = ['username', 'email', 'phone', 'wallet_balance', 'role']


class TopUpSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def create(self, validated_data):
        request = self.context.get('request')
        user = request.user
        amount = validated_data['amount']

        payment = Payment.objects.create(
            user=user,
            amount=amount,
            transaction_type='topup',
            payment_method='visa',
            status='successful',
            transaction_id=f"TOPUP-{user.id}-{Payment.objects.count() + 1}"
        )

        user.profile.refresh_from_db()

        return {
            'payment_id': payment.id,
            'amount': payment.amount,
            'wallet_balance': user.profile.wallet_balance,
            'status': payment.status,
            'transaction_type': payment.transaction_type,
        }