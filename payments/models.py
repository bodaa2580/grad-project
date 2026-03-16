from django.db import models, transaction
from django.contrib.auth.models import User
from django.db.models import F


class Payment(models.Model):
    TRANSACTION_TYPES = [
        ('topup', 'Top Up'),
        ('session_payment', 'Session Payment'),
        ('refund', 'Refund'),
    ]

    PAYMENT_METHODS = [
        ('visa', 'Visa'),
        ('cash', 'Cash'),
        ('wallet', 'Wallet'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('successful', 'Successful'),
        ('failed', 'Failed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=30, choices=TRANSACTION_TYPES)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    is_processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.transaction_type} - {self.amount}"

    def save(self, *args, **kwargs):
        old_status = None
        if self.pk:
            old_payment = Payment.objects.filter(pk=self.pk).values('status', 'is_processed').first()
            if old_payment:
                old_status = old_payment['status']

        super().save(*args, **kwargs)

        should_topup = (
            self.transaction_type == 'topup'
            and self.status == 'successful'
            and not self.is_processed
            and old_status != 'successful'
        )

        if should_topup:
            with transaction.atomic():
                self.user.profile.wallet_balance = F('wallet_balance') + self.amount
                self.user.profile.save(update_fields=['wallet_balance'])

                Payment.objects.filter(pk=self.pk, is_processed=False).update(is_processed=True)
                self.is_processed = True