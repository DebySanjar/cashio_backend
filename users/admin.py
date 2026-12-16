from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User, EmailVerification


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'full_name', 'holat', 'is_staff', 'created_at']
    list_filter = ['is_active', 'is_staff', 'created_at']
    search_fields = ['email', 'full_name']
    ordering = ['-created_at']
    readonly_fields = ['id', 'created_at', 'updated_at']
    actions = ['block_users', 'unblock_users']

    fieldsets = (
        ('Asosiy', {'fields': ('id', 'email', 'password')}),
        ('Shaxsiy ma\'lumot', {'fields': ('full_name',)}),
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
            return format_html('<span style="color:#2ecc71">✔ Faol</span>')
        return format_html('<span style="color:#e74c3c">✘ Bloklangan</span>')
    holat.short_description = "Holat"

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
