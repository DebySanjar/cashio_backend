from decimal import Decimal
from django.db.models import Sum
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter

from .models import Transaction
from .serializers import TransactionSerializer, TransactionSummarySerializer
from .filters import filter_transactions


class TransactionListCreateView(generics.ListCreateAPIView):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Transaction.objects.filter(
            user=self.request.user
        ).select_related('category')
        return filter_transactions(queryset, self.request.query_params)


class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)


@extend_schema(
    parameters=[
        OpenApiParameter('month', int, description='Oy (1-12)'),
        OpenApiParameter('year', int, description='Yil'),
    ],
    responses={200: TransactionSummarySerializer}
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def transaction_summary(request):
    from datetime import date

    month = request.query_params.get('month', date.today().month)
    year = request.query_params.get('year', date.today().year)

    queryset = Transaction.objects.filter(
        user=request.user,
        date__month=month,
        date__year=year
    )

    total_income = queryset.filter(type='income').aggregate(
        total=Sum('amount')
    )['total'] or Decimal('0')

    total_expense = queryset.filter(type='expense').aggregate(
        total=Sum('amount')
    )['total'] or Decimal('0')

    return Response({
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': total_income - total_expense,
        'period': f'{year}-{str(month).zfill(2)}'
    })
