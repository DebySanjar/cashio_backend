from django.utils import timezone
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from .models import NotificationRecipient
from .serializers import NotificationSerializer


class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return [
            recipient.notification
            for recipient in NotificationRecipient.objects.filter(
                user=self.request.user
            ).select_related('notification').order_by('-notification__created_at')
        ]


@extend_schema(responses={200: {'description': 'Bildirishnoma ko\'rildi'}})
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_as_seen(request, pk):
    recipient = NotificationRecipient.objects.filter(
        notification_id=pk,
        user=request.user
    ).first()

    if not recipient:
        return Response({'detail': 'Topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    if not recipient.is_seen:
        recipient.is_seen = True
        recipient.seen_at = timezone.now()
        recipient.save(update_fields=['is_seen', 'seen_at'])

    return Response({'detail': 'Ko\'rildi'})
