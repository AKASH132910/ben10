
from django.contrib import admin
from .models import Customer, Vehicle, Booking


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'vehicle_name',
        'vehicle_number',
        'vehicle_category',
        'fuel_type',
        'availability'
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'vehicle',
        'start_datetime',
        'end_datetime',
        'rental_type',
        'booking_status'
    )

    list_filter = ('booking_status', 'rental_type')

    search_fields = (
        'customer__user__username',
        'vehicle__vehicle_name',
        'vehicle__vehicle_number'
    )

    list_editable = ('booking_status',)
