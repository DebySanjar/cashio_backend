from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.db.models import Count, Sum
from .models import User, EmailVerification
from transactions.models import Transaction


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'full_name', 'holat', 'tranzaksiyalar', 'balans', 'created_at']
    list_filter = ['is_active', 'is_staff', 'created_at']
    search_fields = ['email', 'full_name']
    ordering = ['-created_at']
    readonly_fields = ['id', 'created_at', 'updated_at', 'tranzaksiyalar', 'balans', 'kirim', 'chiqim']
    actions = ['block_users', 'unblock_users']

    fieldsets = (
        ('Asosiy', {
            'fields': ('id', 'email', 'password')
        }),
        ('Shaxsiy', {
            'fields': ('full_name',)
        }),
        ('Biznes analitikasi', {
            'fields': ('tranzaksiyalar', 'kirim', 'chiqim', 'balans'),
        }),
        ('Ruxsatlar', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Vaqt', {
            'fields': ('created_at', 'updated_at', 'last_login')
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'password1', 'password2', 'is_active', 'is_staff'),
        }),
    )

    def holat(self, obj):
        if obj.is_active:
            return format_html('<span style="color:#00b894;font-weight:600">✔ Faol</span>')
        return format_html('<span style="color:#e17055;font-weight:600">✘ Bloklangan</span>')
    holat.short_description = "Holat"

    def _get_income(self, obj):
        return Transaction.objects.filter(
            user=obj, type='income'
        ).aggregate(total=Sum('amount'))['total'] or 0

    def _get_expense(self, obj):
        return Transaction.objects.filter(
            user=obj, type='expense'
        ).aggregate(total=Sum('amount'))['total'] or 0

    def tranzaksiyalar(self, obj):
        count = Transaction.objects.filter(user=obj).count()
        return format_html(
            '<span style="background:#e6fffa;color:#00b894;padding:3px 10px;border-radius:20px;font-weight:600">{} ta</span>',
            count
        )
    tranzaksiyalar.short_description = "Tranzaksiyalar"

    def kirim(self, obj):
        amount = self._get_income(obj)
        return format_html(
            '<span style="color:#00b894;font-weight:600">+{:,.0f} so\'m</span>',
            amount
        )
    kirim.short_description = "Jami kirim"

    def chiqim(self, obj):
        amount = self._get_expense(obj)
        return format_html(
            '<span style="color:#e17055;font-weight:600">-{:,.0f} so\'m</span>',
            amount
        )
    chiqim.short_description = "Jami chiqim"

    def balans(self, obj):
        balance = self._get_income(obj) - self._get_expense(obj)
        color = '#00b894' if balance >= 0 else '#e17055'
        sign = '+' if balance >= 0 else ''
        return format_html(
            '<span style="color:{};font-weight:700;font-size:1rem">{}{:,.0f} so\'m</span>',
            color, sign, balance
        )
    balans.short_description = "Balans"

    @admin.action(description='Tanlangan foydalanuvchilarni bloklash')
    def block_users(self, request, queryset):
        queryset.exclude(is_superuser=True).update(is_active=False)

    @admin.action(description='Tanlangan foydalanuvchilarni blokdan chiqarish')
    def unblock_users(self, request, queryset):
        queryset.update(is_active=True)


@admin.register(EmailVerification)
class EmailVerificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'code', 'created_at', 'expires_at']
    readonly_fields = ['created_at']
