from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from .serializers import SpeechToTextSerializer, AISuggestionResponseSerializer
from .services import transcribe_audio, suggest_category


@extend_schema(
    request=SpeechToTextSerializer,
    responses={200: AISuggestionResponseSerializer}
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser])
def speech_to_category(request):
    serializer = SpeechToTextSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    audio_file = serializer.validated_data['audio']
    mime_type = serializer.validated_data.get('mime_type', 'audio/webm')

    audio_bytes = audio_file.read()
    text = transcribe_audio(audio_bytes, mime_type)
    result = suggest_category(text, request.user)

    return Response(result, status=status.HTTP_200_OK)
