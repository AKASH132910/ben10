from django.urls import path
from . import views

app_name = "ridefeatures"
urlpatterns = [
    path('register/', views.register_customer, name='register_customer'),
    path('register/success/', views.register_success, name='register_success'),
]
