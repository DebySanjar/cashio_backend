from rest_framework import serializers


class SpeechToTextSerializer(serializers.Serializer):
    audio = serializers.FileField()
    mime_type = serializers.CharField(default='audio/webm', required=False)


class AISuggestionResponseSerializer(serializers.Serializer):
    transcription = serializers.CharField()
    category_id = serializers.UUIDField(allow_null=True)
    category_name = serializers.CharField(allow_null=True)
    type = serializers.CharField(allow_null=True)
    confidence = serializers.CharField()
