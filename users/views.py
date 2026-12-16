from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from drf_spectacular.utils import extend_schema

from .models import User
from .serializers import RegisterSerializer, LoginSerializer, VerifyEmailSerializer, UserSerializer
from .services import send_verification_email, verify_email_code


@extend_schema(request=RegisterSerializer, responses={201: {'description': 'Kod yuborildi'}})
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    send_verification_email(user)
    return Response(
        {'detail': 'Emailingizga tasdiqlash kodi yuborildi'},
        status=status.HTTP_201_CREATED
    )


@extend_schema(request=VerifyEmailSerializer, responses={200: {'description': 'Token qaytariladi'}})
@api_view(['POST'])
@permission_classes([AllowAny])
def verify_email(request):
    serializer = VerifyEmailSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user, error = verify_email_code(
        serializer.validated_data['email'],
        serializer.validated_data['code']
    )

    if error:
        return Response({'detail': error}, status=status.HTTP_400_BAD_REQUEST)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'user': UserSerializer(user).data})


@extend_schema(request=LoginSerializer, responses={200: {'description': 'Token qaytariladi'}})
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'token': token.key, 'user': UserSerializer(user).data})


@extend_schema(responses={200: {'description': 'Token o\'chirildi'}})
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({'detail': 'Chiqildi'})


@extend_schema(responses={200: UserSerializer})
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    return Response(UserSerializer(request.user).data)
