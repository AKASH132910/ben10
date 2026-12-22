from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User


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