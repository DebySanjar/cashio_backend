from django.contrib.admin import AdminSite


def _patched_index(self, request, extra_context=None):
    from .admin_views import dashboard_stats, top_users_queryset, recent_users_queryset
    extra_context = extra_context or {}
    extra_context['stats'] = dashboard_stats()
    extra_context['top_users'] = top_users_queryset()
    extra_context['recent_users'] = recent_users_queryset()
    return _original_index(self, request, extra_context)


_original_index = AdminSite.index
AdminSite.index = _patched_index
