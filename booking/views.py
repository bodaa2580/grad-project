from django.shortcuts import get_object_or_404
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import status, generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Session
from .serializers import StartSessionSerializer, SessionSerializer


class StartSessionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = StartSessionSerializer(data=request.data, context={'request': request})

        if serializer.is_valid():
            try:
                session = serializer.save()
                return Response(
                    {
                        'message': 'Session started successfully.',
                        'session': SessionSerializer(session).data
                    },
                    status=status.HTTP_201_CREATED
                )
            except DjangoValidationError as e:
                return Response(
                    {'error': e.message},
                    status=status.HTTP_400_BAD_REQUEST
                )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ActiveSessionListView(generics.ListAPIView):
    serializer_class = SessionSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Session.objects.filter(status='active').order_by('-started_at')


class UserSessionListView(generics.ListAPIView):
    serializer_class = SessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Session.objects.filter(user=self.request.user).order_by('-created_at')


class StopSessionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, session_id):
        session = get_object_or_404(Session, id=session_id, user=request.user)

        if session.status != 'active':
            return Response(
                {'error': 'This session is not active.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        session.close_session(status='completed')

        return Response(
            {
                'message': 'Session stopped successfully.',
                'session': SessionSerializer(session).data
            },
            status=status.HTTP_200_OK
        )