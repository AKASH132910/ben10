from django.shortcuts import render, redirect
from django.db import transaction
from .forms import CustomerRegistrationForm
from .models import Customer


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

            return redirect('ridefeatures:register_success')

    else:
        form = CustomerRegistrationForm()

    return render(request, 'register.html', {'form': form})


def register_success(request):
    return render(request, 'register_success.html')
