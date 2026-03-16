from django.urls import path
from .views import StartSessionView, ActiveSessionListView, UserSessionListView, StopSessionView

urlpatterns = [
    path('start/', StartSessionView.as_view(), name='start-session'),
    path('active/', ActiveSessionListView.as_view(), name='active-sessions'),
    path('my-sessions/', UserSessionListView.as_view(), name='my-sessions'),
    path('stop/<int:session_id>/', StopSessionView.as_view(), name='stop-session'),
]