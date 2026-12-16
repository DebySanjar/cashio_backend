from django.contrib import admin
from django.utils.html import format_html
from .models import Notification, NotificationRecipient
from users.models import User


class NotificationRecipientInline(admin.TabularInline):
    model = NotificationRecipient
    extra = 0
    readonly_fields = ['user', 'is_seen', 'seen_at']
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['title', 'yuborilganlar', 'kordilar', 'created_at']
    readonly_fields = ['id', 'created_by', 'created_at', 'yuborilganlar', 'kordilar']
    inlines = [NotificationRecipientInline]
    ordering = ['-created_at']

    fieldsets = (
        ('Bildirishnoma', {
            'fields': ('id', 'title', 'description')
        }),
        ('Statistika', {
            'fields': ('yuborilganlar', 'kordilar', 'created_by', 'created_at')
        }),
    )

    def yuborilganlar(self, obj):
        count = obj.total_recipients
        return format_html('<b style="color:#3498db">{} ta foydalanuvchi</b>', count)
    yuborilganlar.short_description = "Yuborilganlar"

    def kordilar(self, obj):
        total = obj.total_recipients
        seen = obj.total_seen
        color = '#2ecc71' if seen == total and total > 0 else '#e67e22'
        return format_html('<b style="color:{}">{} / {}</b>', color, seen, total)
    kordilar.short_description = "Ko'rdilar"

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
        if not change:
            users = User.objects.filter(is_active=True, is_staff=False)
            NotificationRecipient.objects.bulk_create([
                NotificationRecipient(notification=obj, user=user)
                for user in users
            ])


@admin.register(NotificationRecipient)
class NotificationRecipientAdmin(admin.ModelAdmin):
    list_display = ['notification', 'user', 'is_seen', 'seen_at']
    list_filter = ['is_seen']
    readonly_fields = ['notification', 'user', 'seen_at']
