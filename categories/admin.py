from django.contrib import admin
from django.utils.html import format_html
from .models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'turi', 'user', 'created_at']
    list_filter = ['type', 'created_at']
    search_fields = ['name', 'user__email']
    ordering = ['name']

    def turi(self, obj):
        if obj.type == 'income':
            return format_html('<span style="color:#2ecc71">⬆ Kirim</span>')
        return format_html('<span style="color:#e74c3c">⬇ Chiqim</span>')
    turi.short_description = "Turi"
