from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.db.models import Count, Sum, Value, DecimalField, Q
from django.db.models.functions import Coalesce
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'full_name', 'holat', 'created_at']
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

    def holat(self, obj):
        if obj.is_active:
            return format_html('<span style="color:#10b981;font-weight:600">● Faol</span>')
        return format_html('<span style="color:#ef4444;font-weight:600">● Bloklangan</span>')
    holat.short_description = "Holat"

    def tranzaksiyalar(self, obj):
        from transactions.models import Transaction
        count = Transaction.objects.filter(user=obj).count()
        return format_html('<b>{}</b> ta', count)
    tranzaksiyalar.short_description = "Tranzaksiyalar"

    def kirim(self, obj):
        from transactions.models import Transaction
        amount = Transaction.objects.filter(
            user=obj, type='income'
        ).aggregate(total=Sum('amount'))['total'] or 0
        return format_html('<span style="color:#10b981">+{:,.0f}</span>', amount)
    kirim.short_description = "Kirim (so'm)"

    def chiqim(self, obj):
        from transactions.models import Transaction
        amount = Transaction.objects.filter(
            user=obj, type='expense'
        ).aggregate(total=Sum('amount'))['total'] or 0
        return format_html('<span style="color:#ef4444">-{:,.0f}</span>', amount)
    chiqim.short_description = "Chiqim (so'm)"

    def balans(self, obj):
        from transactions.models import Transaction
        income = Transaction.objects.filter(
            user=obj, type='income'
        ).aggregate(total=Sum('amount'))['total'] or 0
        expense = Transaction.objects.filter(
            user=obj, type='expense'
        ).aggregate(total=Sum('amount'))['total'] or 0
        bal = income - expense
        color = '#10b981' if bal >= 0 else '#ef4444'
        sign = '+' if bal >= 0 else ''
        return format_html(
            '<span style="color:{};font-weight:600">{}{:,.0f}</span>',
            color, sign, bal
        )
    balans.short_description = "Balans (so'm)"

    @admin.action(description='Bloklash')
    def block_users(self, request, queryset):
        queryset.exclude(is_superuser=True).update(is_active=False)

    @admin.action(description='Blokdan chiqarish')
    def unblock_users(self, request, queryset):
        queryset.update(is_active=True)
