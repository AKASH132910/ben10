from django.db import models
from django.conf import settings


# =========================
# CUSTOMER MODEL
# =========================

class Customer(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username


# =========================
# VEHICLE MODEL
# =========================

class Vehicle(models.Model):

    VEHICLE_CATEGORY = [
        ('TWO_WHEELER', 'Two Wheeler'),
        ('FOUR_WHEELER', 'Four Wheeler'),
    ]

    FUEL_TYPE = [
        ('EV', 'Electric'),
        ('PETROL', 'Petrol'),
        ('DIESEL', 'Diesel'),
    ]

    vehicle_name = models.CharField(max_length=100)

    vehicle_number = models.CharField(
        max_length=20,
        unique=True
    )

    vehicle_category = models.CharField(
        max_length=20,
        choices=VEHICLE_CATEGORY
    )

    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_TYPE
    )

    price_per_hour = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.vehicle_name


# =========================
# BOOKING MODEL
# =========================

class Booking(models.Model):

    RENTAL_TYPE = [
        ('HOURLY', 'Hourly'),
        ('DAILY', 'Daily'),
    ]

    BOOKING_STATUS = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('REJECTED', 'Rejected'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    start_datetime = models.DateTimeField()

    end_datetime = models.DateTimeField()

    rental_type = models.CharField(
        max_length=10,
        choices=RENTAL_TYPE
    )

    driver_required = models.BooleanField(default=False)

    booking_status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='PENDING'
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return f"{self.customer.user.username} - {self.vehicle.vehicle_name}"