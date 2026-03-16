from datetime import timedelta
from decimal import Decimal

from django.db import models, transaction
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone

from devices.models import Device
from payments.models import Payment


class Session(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    device = models.ForeignKey(Device, on_delete=models.CASCADE)

    started_at = models.DateTimeField(blank=True, null=True)
    expected_end_at = models.DateTimeField(blank=True, null=True)
    ended_at = models.DateTimeField(blank=True, null=True)

    rate_per_hour = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    opening_balance = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.device.name} - {self.status}"

    def close_session(self, status='completed'):
        if self.status == 'active':
            self.status = status
            self.ended_at = timezone.now()
            self.save(update_fields=['status', 'ended_at'])

            self.device.status = 'available'
            self.device.save(update_fields=['status'])

    def save(self, *args, **kwargs):
        old_status = None
        if self.pk:
            old_session = Session.objects.filter(pk=self.pk).values('status').first()
            if old_session:
                old_status = old_session['status']

        should_start_session = (
            self.status == 'active'
            and not self.is_processed
            and not self.pk
        )

        with transaction.atomic():
            if should_start_session:
                self.user.profile.refresh_from_db()
                self.device.refresh_from_db()

                if self.device.status != 'available':
                    raise ValidationError("This device is not available.")

                if self.user.profile.wallet_balance <= 0:
                    raise ValidationError("Insufficient wallet balance.")

                self.started_at = timezone.now()
                self.rate_per_hour = self.device.price_per_hour
                self.opening_balance = self.user.profile.wallet_balance
                self.total_cost = self.opening_balance

                playable_hours = Decimal(self.opening_balance) / Decimal(self.rate_per_hour)
                playable_seconds = int(playable_hours * Decimal('3600'))

                if playable_seconds <= 0:
                    raise ValidationError("Not enough balance to start session.")

                self.expected_end_at = self.started_at + timedelta(seconds=playable_seconds)

            super().save(*args, **kwargs)

            if should_start_session:
                self.user.profile.wallet_balance = Decimal('0.00')
                self.user.profile.save(update_fields=['wallet_balance'])

                self.device.status = 'in_use'
                self.device.save(update_fields=['status'])

                Payment.objects.create(
                    user=self.user,
                    amount=self.total_cost,
                    transaction_type='session_payment',
                    payment_method='wallet',
                    status='successful',
                    transaction_id=f"SESSION-{self.pk}"
                )

                self.is_processed = True
                super().save(update_fields=['is_processed'])

            if old_status == 'active' and self.status in ['completed', 'cancelled']:
                if not self.ended_at:
                    self.ended_at = timezone.now()
                    super().save(update_fields=['ended_at'])

                self.device.status = 'available'
                self.device.save(update_fields=['status'])