from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.db.models import Count, Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from .models import User, EmailVerification


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'full_name', 'holat', 'tranzaksiyalar', 'balans', 'created_at']
    list_filter = ['is_active', 'is_staff', 'created_at']
    search_fields = ['email', 'full_name']
    ordering = ['-created_at']
    readonly_fields = ['id', 'created_at', 'updated_at', 'tranzaksiyalar', 'balans', 'kirim', 'chiqim']
    actions = ['block_users', 'unblock_users']

    fieldsets = (
        ('Asosiy', {'fields': ('id', 'email', 'password')}),
        ('Shaxsiy', {'fields': ('full_name',)}),
        ('Analitika', {'fields': ('tranzaksiyalar', 'kirim', 'chiqim', 'balans')}),
        ('Ruxsatlar', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Vaqt', {'fields': ('created_at', 'updated_at', 'last_login')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'password1', 'password2', 'is_active', 'is_staff'),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _tx_count=Count('transactions'),
            _income=Coalesce(
                Sum('transactions__amount', filter=__import__('django.db.models', fromlist=['Q']).Q(transactions__type='income')),
                Value(0), output_field=DecimalField()
            ),
            _expense=Coalesce(
                Sum('transactions__amount', filter=__import__('django.db.models', fromlist=['Q']).Q(transactions__type='expense')),
                Value(0), output_field=DecimalField()
            ),
        )

    def holat(self, obj):
        if obj.is_active:
            return format_html('<span style="color:#10b981;font-weight:600">● Faol</span>')
        return format_html('<span style="color:#ef4444;font-weight:600">● Bloklangan</span>')
    holat.short_description = "Holat"

    def tranzaksiyalar(self, obj):
        return format_html('<b>{}</b> ta', obj._tx_count)
    tranzaksiyalar.short_description = "Tranzaksiyalar"
    tranzaksiyalar.admin_order_field = '_tx_count'

    def kirim(self, obj):
        return format_html('<span style="color:#10b981">+{:,.0f}</span>', obj._income)
    kirim.short_description = "Kirim (so'm)"

    def chiqim(self, obj):
        return format_html('<span style="color:#ef4444">−{:,.0f}</span>', obj._expense)
    chiqim.short_description = "Chiqim (so'm)"

    def balans(self, obj):
        bal = obj._income - obj._expense
        color = '#10b981' if bal >= 0 else '#ef4444'
        sign = '+' if bal >= 0 else ''
        return format_html('<span style="color:{};font-weight:600">{}{:,.0f}</span>', color, sign, bal)
    balans.short_description = "Balans (so'm)"
    balans.admin_order_field = None

    @admin.action(description='Bloklash')
    def block_users(self, request, queryset):
        queryset.exclude(is_superuser=True).update(is_active=False)

    @admin.action(description='Blokdan chiqarish')
    def unblock_users(self, request, queryset):
        queryset.update(is_active=True)


@admin.register(EmailVerification)
class EmailVerificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'code', 'created_at', 'expires_at']
    readonly_fields = ['created_at']
