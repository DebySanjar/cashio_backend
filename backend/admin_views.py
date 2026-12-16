from django.contrib.admin import AdminSite
from django.contrib.auth.decorators import user_passes_test
from django.utils import timezone
from django.db.models import Count, Sum, F, ExpressionWrapper, DecimalField
from django.shortcuts import render

from users.models import User
from transactions.models import Transaction


def dashboard_stats():
    today = timezone.now().date()
    month_start = today.replace(day=1)

    return {
        'total_users': User.objects.filter(is_staff=False).count(),
        'active_users': User.objects.filter(is_active=True, is_staff=False).count(),
        'blocked_users': User.objects.filter(is_active=False, is_staff=False).count(),
        'today_users': User.objects.filter(created_at__date=today, is_staff=False).count(),
        'month_users': User.objects.filter(created_at__date__gte=month_start, is_staff=False).count(),
        'total_transactions': Transaction.objects.count(),
    }


def top_users_queryset():
    users = User.objects.filter(is_staff=False).annotate(
        tx_count=Count('transactions')
    ).order_by('-tx_count')[:10]

    result = []
    for user in users:
        income = Transaction.objects.filter(
            user=user, type='income'
        ).aggregate(total=Sum('amount'))['total'] or 0

        expense = Transaction.objects.filter(
            user=user, type='expense'
        ).aggregate(total=Sum('amount'))['total'] or 0

        user.balance = income - expense
        result.append(user)

    return result


def recent_users_queryset():
    return User.objects.filter(is_staff=False).order_by('-created_at')[:8]
