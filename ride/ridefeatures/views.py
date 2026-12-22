from django.shortcuts import render, redirect
from django.db import transaction
from .forms import CustomerRegistrationForm
from .models import Customer,Vehicle
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomerLoginForm
from django.views.decorators.http import require_POST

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

            return redirect('ridefeatures:homepage.html')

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


@require_POST
def logout_customer(request):
    logout(request)
    return redirect('ridefeatures:login_customer')


def homepage(request):
    vehicles = Vehicle.objects.filter(availability=True)
    return render(request, 'homepage.html', {'vehicles': vehicles})
