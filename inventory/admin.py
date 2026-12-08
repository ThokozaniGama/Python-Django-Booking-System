from django.contrib import admin

from .models import Item, CampusStock


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'price_per_day',
        'active',
        'created_at',
    )

    list_filter = (
        'category',
        'active',
    )

    search_fields = (
        'name',
        'description',
    )

    def has_module_permission(self, request):
        return request.user.is_authenticated

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    def has_add_permission(self, request):
        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]

    def has_change_permission(self, request, obj=None):
        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]

    def has_delete_permission(self, request, obj=None):
        return request.user.role in [
            'super_executive',
            'executive',
        ]


# If supervisor = campus 1 then restrict interactions to campus 1
@admin.register(CampusStock)
class CampusStockAdmin(admin.ModelAdmin):

    list_display = (
        'item',
        'campus',
        'quantity',
        'updated_at',
    )

    list_filter = (
        'campus',
        'item',
    )

    search_fields = (
        'item__name',
        'campus__name',
    )

    def has_module_permission(self, request):
        return request.user.is_authenticated

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    def has_add_permission(self, request):
        if not request.user.is_authenticated:
            return False

        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]

    def has_change_permission(self, request, obj=None):
        if not request.user.is_authenticated:
            return False

        role = request.user.role

        # Executives can manage stock at every campus.
        if role in [
            'super_executive',
            'executive',
        ]:
            return True

        # Supervisor can only change stock
        # belonging to their default campus.
        if role == 'supervisor':
            if obj is None:
                return True

            return obj.campus_id == request.user.default_campus_id

        return False

    def has_delete_permission(self, request, obj=None):
        if not request.user.is_authenticated:
            return False

        role = request.user.role

        # Executives can remove stock at every campus.
        if role in [
            'super_executive',
            'executive',
        ]:
            return True

        # Supervisor can remove stock only
        # from their default campus.
        if role == 'supervisor':
            if obj is None:
                return True

            return obj.campus_id == request.user.default_campus_id

        return False