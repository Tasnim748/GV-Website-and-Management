from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import CustomerRegistrationForm, CustomerLoginForm


def register_view(request):
    """
    Customer registration view.
    Creates a new user account and logs them in automatically.
    """
    # Redirect authenticated users to homepage
    if request.user.is_authenticated:
        return redirect('website:landing')
    
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Log the user in automatically after registration
                login(request, user)
                messages.success(
                    request,
                    f'Welcome to Greenvill Outdoors, {user.first_name}! Your account has been created successfully.'
                )
                return redirect('website:landing')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
        else:
            # Display form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomerRegistrationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/register.html', context)


def login_view(request):
    """
    Customer login view.
    Authenticates user with phone number and password.
    """
    # Redirect authenticated users to homepage
    if request.user.is_authenticated:
        return redirect('website:landing')
    
    if request.method == 'POST':
        form = CustomerLoginForm(request, data=request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data.get('username')  # 'username' field contains phone number
            password = form.cleaned_data.get('password')
            
            # Authenticate user
            user = authenticate(request, username=phone_number, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                
                # Redirect to 'next' parameter if exists, otherwise to homepage
                next_url = request.GET.get('next', 'website:landing')
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid phone number or password.')
        else:
            messages.error(request, 'Invalid phone number or password.')
    else:
        form = CustomerLoginForm()
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/login.html', context)


@login_required
def logout_view(request):
    """
    Logout view.
    Logs out the current user and redirects to homepage.
    """
    user_name = request.user.first_name
    logout(request)
    messages.success(request, f'Goodbye, {user_name}! You have been logged out successfully.')
    return redirect('website:landing')
