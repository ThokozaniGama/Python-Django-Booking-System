from django.contrib import admin

from .models import Booking, BookingItem, BookingService


class BookingItemInline(admin.TabularInline):
    model = BookingItem
    extra = 0


class BookingServiceInline(admin.TabularInline):
    model = BookingService
    extra = 0


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'campus',
        'start_date',
        'end_date',
        'status',
        'total_cost',
    )

    list_filter = (
        'campus',
        'status',
    )

    search_fields = (
        'customer__username',
        'customer__first_name',
        'customer__last_name',
    )

    inlines = [
        BookingItemInline,
        BookingServiceInline,
    ]

    # ---------------------------------------------------------
    # MODULE ACCESS
    # ---------------------------------------------------------

    def has_module_permission(self, request):
        return request.user.is_authenticated

    # ---------------------------------------------------------
    # VIEW BOOKINGS
    # ---------------------------------------------------------

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    # ---------------------------------------------------------
    # CREATE BOOKINGS
    # ---------------------------------------------------------

    def has_add_permission(self, request):
        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]

    # ---------------------------------------------------------
    # EDIT BOOKINGS
    # ---------------------------------------------------------

    def has_change_permission(self, request, obj=None):
        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]

    # ---------------------------------------------------------
    # DELETE BOOKINGS
    # ---------------------------------------------------------

    def has_delete_permission(self, request, obj=None):
        return request.user.role in [
            'super_executive',
            'executive',
            'supervisor',
        ]