from django.utils import timezone
from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User
from .models import Customer, Vehicle, Booking


class CustomerRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    phone_number = forms.CharField(max_length=15, required=True)

    class Meta:
        model = User
        fields = [
            'username','first_name', 'last_name', 'email', 'phone_number', 'password1','password2',
        ]

    # field_order = [
    #     'username',
    #     'first_name',
    #     'last_name',
    #     'email',
    #     'phone_number',
    #     'password1',
    #     'password2',
    # ]

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already exists")

        return email
    
    
class CustomerLoginForm(AuthenticationForm):
    pass



class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'start_datetime',
            'end_datetime',
            'rental_type',
            'driver_required'
        ]
        widgets = {
            'start_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def clean(self):
        cleaned_data = super().clean()

        start = cleaned_data.get('start_datetime')
        end = cleaned_data.get('end_datetime')
        
        if start and start < timezone.now():
            self.add_error('start_datetime', 'You cannot book a vehicle for a past date or time.')

        if start and end and end <= start:
            self.add_error('end_datetime', 'End date and time must be later than start date and time.')
            
        vehicle = self.initial.get('vehicle')

        if start and end and vehicle:
         overlapping = Booking.objects.filter(
         vehicle=vehicle,
         start_datetime__lt=end,
         end_datetime__gt=start
         ).exclude(
           booking_status__in=['CANCELLED', 'REJECTED']
         )

        if overlapping.exists():
             self.add_error(
            'start_datetime',
            'This vehicle is already booked during the selected time.'
           )

        return cleaned_data
