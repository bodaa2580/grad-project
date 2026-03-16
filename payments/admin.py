from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'transaction_type', 'payment_method', 'status', 'created_at')
    list_filter = ('transaction_type', 'payment_method', 'status')
    search_fields = ('user__username', 'transaction_id')