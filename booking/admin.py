from django.contrib import admin
from .models import Session


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'device',
        'started_at',
        'expected_end_at',
        'ended_at',
        'rate_per_hour',
        'opening_balance',
        'total_cost',
        'status',
    )
    list_filter = ('status', 'device')
    search_fields = ('user__username', 'device__name')
    readonly_fields = (
        'started_at',
        'expected_end_at',
        'ended_at',
        'rate_per_hour',
        'opening_balance',
        'total_cost',
        'is_processed',
        'created_at',
    )