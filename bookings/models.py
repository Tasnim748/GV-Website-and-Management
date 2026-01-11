from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta


class Facility(models.Model):
    """
    Represents a bookable facility at Greenvill Outdoors.
    Can be either hourly sport facilities or event venues.
    """
    
    FACILITY_TYPE_CHOICES = [
        ('HOURLY_SPORT', 'Hourly Sport Facility'),
        ('EVENT_VENUE', 'Event Venue'),
    ]
    
    name = models.CharField(
        max_length=100,
        help_text="Name of the facility (e.g., 'Football Turf 5-A-Side')"
    )
    
    slug = models.SlugField(
        max_length=100,
        unique=True,
        help_text="URL-friendly identifier"
    )
    
    facility_type = models.CharField(
        max_length=20,
        choices=FACILITY_TYPE_CHOICES,
        help_text="Type of facility - hourly or event-based"
    )
    
    hourly_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Hourly rate in BDT (for hourly facilities only)"
    )
    
    capacity = models.IntegerField(
        help_text="Maximum number of people/players"
    )
    
    description = models.TextField(
        help_text="Detailed description of the facility"
    )
    
    image = models.ImageField(
        upload_to='facilities/',
        null=True,
        blank=True,
        help_text="Facility image"
    )
    
    is_active = models.BooleanField(
        default=True,
        help_text="Is this facility available for booking?"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Facility'
        verbose_name_plural = 'Facilities'
        ordering = ['facility_type', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_facility_type_display()})"


class Booking(models.Model):
    """
    Represents a booking or event inquiry.
    Hourly bookings are auto-confirmed, event bookings require admin approval.
    """
    
    BOOKING_TYPE_CHOICES = [
        ('HOURLY', 'Hourly Booking'),
        ('EVENT', 'Event Inquiry'),
    ]
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending Review'),
        ('APPROVED', 'Approved'),
        ('CONFIRMED', 'Confirmed'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text="Customer who made the booking"
    )
    
    facility = models.ForeignKey(
        Facility,
        on_delete=models.CASCADE,
        related_name='bookings',
        help_text="Facility being booked"
    )
    
    booking_type = models.CharField(
        max_length=10,
        choices=BOOKING_TYPE_CHOICES,
        help_text="Type of booking"
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING',
        help_text="Current status of the booking"
    )
    
    start_datetime = models.DateTimeField(
        help_text="Start date and time of the booking"
    )
    
    end_datetime = models.DateTimeField(
        help_text="End date and time of the booking"
    )
    
    guest_count = models.IntegerField(
        null=True,
        blank=True,
        help_text="Expected number of guests (for events only)"
    )
    
    special_requests = models.TextField(
        blank=True,
        help_text="Special requests (catering, decorations, etc.)"
    )
    
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Total booking amount in BDT"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['facility', 'start_datetime', 'end_datetime']),
            models.Index(fields=['customer', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.facility.name} - {self.customer.get_full_name()} ({self.get_status_display()})"
    
    def clean(self):
        """
        Validate booking data before saving.
        """
        # Ensure end_datetime is after start_datetime
        if self.start_datetime and self.end_datetime:
            if self.end_datetime <= self.start_datetime:
                raise ValidationError("End time must be after start time.")
        
        # Check for overlapping bookings
        if self.pk is None:  # Only check for new bookings
            if self.is_overlapping(self.facility, self.start_datetime, self.end_datetime):
                raise ValidationError(
                    f"This time slot overlaps with an existing booking for {self.facility.name}."
                )
    
    def save(self, *args, **kwargs):
        # Auto-calculate total_amount for hourly bookings
        if self.booking_type == 'HOURLY' and self.facility.hourly_rate:
            duration_hours = self.calculate_duration()
            self.total_amount = self.facility.hourly_rate * duration_hours
        
        # Auto-confirm hourly bookings
        if self.booking_type == 'HOURLY' and self.status == 'PENDING':
            self.status = 'CONFIRMED'
        
        super().save(*args, **kwargs)
    
    def calculate_duration(self):
        """
        Calculate booking duration in hours.
        """
        if self.start_datetime and self.end_datetime:
            duration = self.end_datetime - self.start_datetime
            return duration.total_seconds() / 3600  # Convert to hours
        return 0
    
    @classmethod
    def is_overlapping(cls, facility, start_datetime, end_datetime, exclude_booking_id=None):
        """
        Check if a time slot overlaps with existing confirmed bookings.
        
        Args:
            facility: Facility object
            start_datetime: Proposed start time
            end_datetime: Proposed end time
            exclude_booking_id: Booking ID to exclude from check (for updates)
        
        Returns:
            Boolean indicating if there's an overlap
        """
        overlapping_bookings = cls.objects.filter(
            facility=facility,
            status__in=['CONFIRMED', 'APPROVED'],
        ).filter(
            # Check for any overlap: new booking starts before existing ends AND new booking ends after existing starts
            start_datetime__lt=end_datetime,
            end_datetime__gt=start_datetime
        )
        
        if exclude_booking_id:
            overlapping_bookings = overlapping_bookings.exclude(pk=exclude_booking_id)
        
        return overlapping_bookings.exists()
    
    @classmethod
    def get_available_slots(cls, facility, date, slot_duration_hours=1):
        """
        Get available time slots for a facility on a specific date.
        
        Args:
            facility: Facility object
            date: Date object
            slot_duration_hours: Duration of each slot in hours (default: 1)
        
        Returns:
            List of tuples: [(start_time, end_time, is_available), ...]
        """
        # Define business hours (6 AM to 11 PM)
        business_start_hour = 6
        business_end_hour = 23
        
        slots = []
        current_time = timezone.make_aware(
            timezone.datetime.combine(date, timezone.datetime.min.time()).replace(hour=business_start_hour)
        )
        end_time = timezone.make_aware(
            timezone.datetime.combine(date, timezone.datetime.min.time()).replace(hour=business_end_hour)
        )
        
        while current_time < end_time:
            slot_end = current_time + timedelta(hours=slot_duration_hours)
            is_available = not cls.is_overlapping(facility, current_time, slot_end)
            
            slots.append({
                'start': current_time,
                'end': slot_end,
                'is_available': is_available,
                'display_time': current_time.strftime('%I:%M %p')
            })
            
            current_time = slot_end
        
        return slots
