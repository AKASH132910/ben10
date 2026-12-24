from django.urls import path
from . import views

app_name = "ridefeatures"
urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('register/', views.register_customer, name='register_customer'),
    path('login/', views.login_customer, name='login_customer'),
    path('logout/', views.logout_customer, name='logout_customer'),
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('book/<int:vehicle_id>/', views.book_vehicle, name='book_vehicle'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]
