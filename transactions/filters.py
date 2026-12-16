from django.db.models import Q
from .models import Transaction


def filter_transactions(queryset, params):
    transaction_type = params.get('type')
    category_id = params.get('category')
    date_from = params.get('date_from')
    date_to = params.get('date_to')
    search = params.get('search')

    if transaction_type:
        queryset = queryset.filter(type=transaction_type)
    if category_id:
        queryset = queryset.filter(category_id=category_id)
    if date_from:
        queryset = queryset.filter(date__gte=date_from)
    if date_to:
        queryset = queryset.filter(date__lte=date_to)
    if search:
        queryset = queryset.filter(
            Q(description__icontains=search) |
            Q(category__name__icontains=search)
        )

    return queryset
