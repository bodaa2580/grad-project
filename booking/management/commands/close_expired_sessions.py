from django.core.management.base import BaseCommand
from django.utils import timezone

from booking.models import Session


class Command(BaseCommand):
    help = 'Close all expired active sessions'

    def handle(self, *args, **kwargs):
        now = timezone.now()

        expired_sessions = Session.objects.filter(
            status='active',
            expected_end_at__lte=now
        )

        count = 0
        for session in expired_sessions:
            session.close_session(status='completed')
            count += 1

        self.stdout.write(
            self.style.SUCCESS(f'{count} expired sessions closed successfully.')
        )