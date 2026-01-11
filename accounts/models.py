from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.validators import RegexValidator


class UserManager(BaseUserManager):
    """
    Custom manager for User model where phone_number is the unique identifier
    instead of username.
    """
    
    def create_user(self, phone_number, password=None, **extra_fields):
        """
        Create and save a regular user with the given phone number and password.
        """
        if not phone_number:
            raise ValueError('The Phone Number field must be set')
        
        # Set default values
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        extra_fields.setdefault('is_customer', True)
        
        # Create user instance
        user = self.model(phone_number=phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, phone_number, password=None, **extra_fields):
        """
        Create and save a superuser with the given phone number and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_customer', False)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(phone_number, password, **extra_fields)


class User(AbstractUser):
    """
    Custom User model for Greenvill Outdoors.
    Uses phone number as the primary identifier instead of username.
    """
    
    # Phone number validator for Bangladesh format (11 digits starting with 01)
    phone_regex = RegexValidator(
        regex=r'^01[0-9]{9}$',
        message="Phone number must be in the format: '01XXXXXXXXX'. Exactly 11 digits starting with 01."
    )
    
    phone_number = models.CharField(
        validators=[phone_regex],
        max_length=11,
        unique=True,
        help_text="11-digit phone number starting with 01"
    )
    
    is_customer = models.BooleanField(
        default=True,
        help_text="Designates whether this user is a customer."
    )
    
    # Make username optional (not required for our system)
    username = models.CharField(
        max_length=150,
        unique=True,
        blank=True,
        null=True
    )
    
    # Use phone_number as the login identifier
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'email']
    
    # Attach the custom manager
    objects = UserManager()
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.phone_number})"
    
    def save(self, *args, **kwargs):
        # Auto-generate username from phone number if not provided
        if not self.username:
            self.username = self.phone_number
        super().save(*args, **kwargs)

