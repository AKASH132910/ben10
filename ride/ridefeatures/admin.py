from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Customer, Vehicle, Booking

admin.site.register(Customer)
admin.site.register(Vehicle)
admin.site.register(Booking)