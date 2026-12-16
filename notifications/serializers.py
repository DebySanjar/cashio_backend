from rest_framework import serializers
from .models import Notification, NotificationRecipient


class NotificationSerializer(serializers.ModelSerializer):
    is_seen = serializers.SerializerMethodField()

    class Meta:
        model = Notification
        fields = ['id', 'title', 'description', 'created_at', 'is_seen']

    def get_is_seen(self, obj):
        user = self.context['request'].user
        recipient = obj.recipients.filter(user=user).first()
        return recipient.is_seen if recipient else False
