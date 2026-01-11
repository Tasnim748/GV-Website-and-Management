from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.validators import RegexValidator

User = get_user_model()


class CustomerRegistrationForm(UserCreationForm):
    """
    Registration form for new customers.
    Uses phone number instead of username.
    """
    
    phone_regex = RegexValidator(
        regex=r'^01[0-9]{9}$',
        message="Phone number must be 11 digits starting with 01 (e.g., 01712345678)"
    )
    
    phone_number = forms.CharField(
        max_length=11,
        validators=[phone_regex],
        widget=forms.TextInput(attrs={
            'placeholder': '01XXXXXXXXX',
            'class': 'form-input',
        }),
        help_text="Enter your 11-digit phone number"
    )
    
    first_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'First Name',
            'class': 'form-input',
        })
    )
    
    last_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Last Name',
            'class': 'form-input',
        })
    )
    
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={
            'placeholder': 'email@example.com (optional)',
            'class': 'form-input',
        })
    )
    
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'class': 'form-input',
        }),
        help_text="Minimum 8 characters"
    )
    
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm Password',
            'class': 'form-input',
        })
    )
    
    class Meta:
        model = User
        fields = ['phone_number', 'first_name', 'last_name', 'email', 'password1', 'password2']
    
    def clean_phone_number(self):
        """
        Validate that phone number is unique.
        """
        phone_number = self.cleaned_data.get('phone_number')
        if User.objects.filter(phone_number=phone_number).exists():
            raise forms.ValidationError(
                "This phone number is already registered. Please login instead."
            )
        return phone_number


class CustomerLoginForm(AuthenticationForm):
    """
    Login form using phone number instead of username.
    """
    
    username = forms.CharField(
        label="Phone Number",
        max_length=11,
        widget=forms.TextInput(attrs={
            'placeholder': '01XXXXXXXXX',
            'class': 'form-input',
            'autofocus': True,
        })
    )
    
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'class': 'form-input',
        })
    )
