from django.contrib import admin

from .models import Campus


@admin.register(Campus)
class CampusAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'address',
    )

    search_fields = (
        'name',
        'address',
    )

    def has_module_permission(self, request):
        return request.user.is_authenticated

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    def has_add_permission(self, request):
        return request.user.role in [
            'super_executive',
            'executive',
        ]

    def has_change_permission(self, request, obj=None):
        return request.user.role in [
            'super_executive',
            'executive',
        ]

    def has_delete_permission(self, request, obj=None):
        return request.user.role == 'super_executive'