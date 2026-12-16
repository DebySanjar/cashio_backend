from django.contrib import admin
from django.template.response import TemplateResponse
from .admin_views import dashboard_stats, top_users_queryset, recent_users_queryset


class CashioAdminSite(admin.AdminSite):
    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['stats'] = dashboard_stats()
        extra_context['top_users'] = top_users_queryset()
        extra_context['recent_users'] = recent_users_queryset()
        return super().index(request, extra_context)


cashio_admin = CashioAdminSite(name='cashio_admin')
