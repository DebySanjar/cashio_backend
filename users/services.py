import random
import string
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from datetime import timedelta
from .models import EmailVerification


def generate_verification_code():
    return ''.join(random.choices(string.digits, k=6))


def send_verification_email(user):
    code = generate_verification_code()
    expires_at = timezone.now() + timedelta(minutes=10)

    EmailVerification.objects.update_or_create(
        user=user,
        defaults={'code': code, 'expires_at': expires_at}
    )

    send_mail(
        subject='Cashio - Email tasdiqlash kodi',
        message=f'Sizning tasdiqlash kodingiz: {code}\nKod 10 daqiqa davomida amal qiladi.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )


def verify_email_code(email, code):
    try:
        verification = EmailVerification.objects.select_related('user').get(
            user__email=email,
            code=code
        )
    except EmailVerification.DoesNotExist:
        return None, 'Kod noto\'g\'ri'

    if timezone.now() > verification.expires_at:
        return None, 'Kod muddati tugagan'

    user = verification.user
    user.is_active = True
    user.save(update_fields=['is_active'])
    verification.delete()

    return user, None
