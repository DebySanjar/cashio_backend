from django.contrib import admin
from django.utils.html import format_html
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['user', 'turi', 'miqdor', 'category', 'date', 'created_at']
    list_filter = ['type', 'date', 'created_at']
    search_fields = ['user__email', 'description', 'category__name']
    ordering = ['-date', '-created_at']
    readonly_fields = ['id', 'created_at', 'updated_at']
    date_hierarchy = 'date'

    def turi(self, obj):
        if obj.type == 'income':
            return format_html('<span style="color:#2ecc71">⬆ Kirim</span>')
        return format_html('<span style="color:#e74c3c">⬇ Chiqim</span>')
    turi.short_description = "Turi"

    def miqdor(self, obj):
        return format_html('<b>{:,.0f} so\'m</b>', obj.amount)
    miqdor.short_description = "Miqdor"
