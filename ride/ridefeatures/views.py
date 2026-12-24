from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from .forms import CustomerRegistrationForm, CustomerLoginForm, BookingForm
from .models import Customer, Vehicle,Booking

def register_customer(request):

    if request.method == 'POST':

        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():

            with transaction.atomic():
                user = form.save()

                Customer.objects.create(
                    user=user,
                    phone_number=form.cleaned_data['phone_number']
                )

            return redirect('ridefeatures:homepage')

    else:
        form = CustomerRegistrationForm()

    return render(request, 'register.html', {'form': form})




def login_customer(request):

    if request.method == 'POST':

        form = CustomerLoginForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('ridefeatures:homepage')

    else:
        form = CustomerLoginForm()

    return render(request, 'login.html', {'form': form})


@login_required
def customer_dashboard(request):

    return render(request, 'dashboard.html')


def logout_customer(request):
    logout(request)
    return redirect('ridefeatures:login_customer')



def homepage(request):
    vehicles = Vehicle.objects.filter(availability=True)
    return render(request, 'homepage.html', {'vehicles': vehicles})





@login_required(login_url=reverse_lazy('ridefeatures:login_customer'))
def book_vehicle(request, vehicle_id):

    vehicle = get_object_or_404(Vehicle, id=vehicle_id, availability=True)

    if request.method == 'POST':
        form = BookingForm(request.POST, initial={'vehicle': vehicle})
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user.customer
            booking.vehicle = vehicle
            booking.save()

            return redirect('ridefeatures:homepage')

    else:
       form = BookingForm(initial={'vehicle': vehicle})
       
    return render(request, 'booking.html', {
        'form': form,
        'vehicle': vehicle
    })
    
@login_required(login_url='ridefeatures:login_customer')
def my_bookings(request):
    bookings = Booking.objects.filter(
        customer=request.user.customer
    ).order_by('-id')

    return render(request, 'my_bookings.html', {
        'bookings': bookings
    })
    


@login_required(login_url='ridefeatures:login_customer')
@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user.customer
    )

    if booking.booking_status == 'PENDING':
        booking.booking_status = 'CANCELLED'
        booking.save()

    return redirect('ridefeatures:my_bookings')