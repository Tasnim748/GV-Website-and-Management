from django.contrib import admin
from .models import Facility, Booking


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    """
    Admin interface for Facility model.
    """
    list_display = ['name', 'facility_type', 'hourly_rate', 'capacity', 'is_active', 'created_at']
    list_filter = ['facility_type', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['facility_type', 'name']
    
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'facility_type', 'description')
        }),
        ('Pricing & Capacity', {
            'fields': ('hourly_rate', 'capacity')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """
    Admin interface for Booking model.
    Allows staff to review, approve, and manage bookings.
    """
    list_display = [
        'id',
        'customer',
        'facility',
        'booking_type',
        'status',
        'start_datetime',
        'end_datetime',
        'total_amount',
        'created_at'
    ]
    
    list_filter = [
        'booking_type',
        'status',
        'facility',
        'created_at',
        'start_datetime'
    ]
    
    search_fields = [
        'customer__phone_number',
        'customer__first_name',
        'customer__last_name',
        'facility__name'
    ]
    
    readonly_fields = ['created_at', 'updated_at']
    
    ordering = ['-created_at']
    
    date_hierarchy = 'start_datetime'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('customer', 'facility', 'booking_type', 'status')
        }),
        ('Schedule', {
            'fields': ('start_datetime', 'end_datetime')
        }),
        ('Event Details', {
            'fields': ('guest_count', 'special_requests'),
            'description': 'For event bookings only'
        }),
        ('Financial', {
            'fields': ('total_amount',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['approve_bookings', 'confirm_bookings', 'cancel_bookings']
    
    def approve_bookings(self, request, queryset):
        """Bulk approve pending bookings."""
        updated = queryset.filter(status='PENDING').update(status='APPROVED')
        self.message_user(request, f'{updated} booking(s) approved.')
    approve_bookings.short_description = 'Approve selected bookings'
    
    def confirm_bookings(self, request, queryset):
        """Bulk confirm approved bookings."""
        updated = queryset.filter(status='APPROVED').update(status='CONFIRMED')
        self.message_user(request, f'{updated} booking(s) confirmed.')
    confirm_bookings.short_description = 'Confirm selected bookings'
    
    def cancel_bookings(self, request, queryset):
        """Bulk cancel bookings."""
        updated = queryset.update(status='CANCELLED')
        self.message_user(request, f'{updated} booking(s) cancelled.')
    cancel_bookings.short_description = 'Cancel selected bookings'
