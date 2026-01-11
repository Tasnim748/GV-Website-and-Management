from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.utils import timezone
from datetime import datetime, date
from .models import Facility, Booking


@login_required
def hourly_booking_view(request):
    """
    Hourly booking page for Turf and Pool.
    Allows customers to select a facility, date, and available time slot.
    """
    # Get only hourly sport facilities
    hourly_facilities = Facility.objects.filter(
        facility_type='HOURLY_SPORT',
        is_active=True
    )
    
    if request.method == 'POST':
        facility_id = request.POST.get('facility_id')
        start_datetime_str = request.POST.get('start_datetime')
        
        try:
            facility = get_object_or_404(Facility, id=facility_id, facility_type='HOURLY_SPORT')
            start_datetime = timezone.make_aware(datetime.fromisoformat(start_datetime_str))
            end_datetime = start_datetime + timezone.timedelta(hours=1)
            
            # Check for overlaps
            if Booking.is_overlapping(facility, start_datetime, end_datetime):
                messages.error(request, 'This time slot is no longer available. Please select another slot.')
                return redirect('bookings:hourly_booking')
            
            # Create booking
            booking = Booking.objects.create(
                customer=request.user,
                facility=facility,
                booking_type='HOURLY',
                start_datetime=start_datetime,
                end_datetime=end_datetime,
                status='CONFIRMED'  # Auto-confirm hourly bookings
            )
            
            messages.success(
                request,
                f'Booking confirmed! {facility.name} on {start_datetime.strftime("%B %d, %Y at %I:%M %p")}. '
                f'Total: ৳{booking.total_amount}'
            )
            return redirect('bookings:hourly_booking')
            
        except Exception as e:
            messages.error(request, f'Error creating booking: {str(e)}')
            return redirect('bookings:hourly_booking')
    
    context = {
        'facilities': hourly_facilities,
    }
    return render(request, 'bookings/hourly_booking.html', context)


@login_required
def get_available_slots(request):
    """
    HTMX endpoint to get available time slots for a facility on a specific date.
    Returns HTML snippet with clickable slot buttons.
    """
    facility_id = request.GET.get('facility_id')
    date_str = request.GET.get('date')
    
    if not facility_id or not date_str:
        return HttpResponse('<p class="text-center" style="color: var(--color-text-light);">Please select a facility and date.</p>')
    
    try:
        facility = get_object_or_404(Facility, id=facility_id)
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        # Don't allow booking in the past
        if selected_date < date.today():
            return HttpResponse('<p class="text-center" style="color: var(--color-error);">Cannot book dates in the past.</p>')
        
        # Get available slots
        slots = Booking.get_available_slots(facility, selected_date)
        
        # Render slots as HTML
        html = '<div class="grid grid-cols-2 gap-4" style="margin-top: var(--space-6);">'
        
        for slot in slots:
            if slot['is_available']:
                slot_datetime = slot['start'].isoformat()
                html += f'''
                <button 
                    type="submit" 
                    name="start_datetime" 
                    value="{slot_datetime}"
                    class="btn btn-outline"
                    style="width: 100%;"
                >
                    {slot['display_time']}
                </button>
                '''
            else:
                html += f'''
                <button 
                    type="button" 
                    class="btn" 
                    disabled
                    style="width: 100%; background-color: var(--color-border); color: var(--color-text-light); cursor: not-allowed;"
                >
                    {slot['display_time']} (Booked)
                </button>
                '''
        
        html += '</div>'
        
        if not any(slot['is_available'] for slot in slots):
            html = '<p class="text-center" style="color: var(--color-warning); margin-top: var(--space-6);">No available slots for this date. Please try another date.</p>'
        
        return HttpResponse(html)
        
    except Exception as e:
        return HttpResponse(f'<p class="text-center" style="color: var(--color-error);">Error loading slots: {str(e)}</p>')


@login_required
def event_inquiry_view(request):
    """
    Event inquiry page for Natural Field and Party Shades.
    Creates a booking with PENDING status for admin review.
    """
    # Get only event venue facilities
    event_facilities = Facility.objects.filter(
        facility_type='EVENT_VENUE',
        is_active=True
    )
    
    if request.method == 'POST':
        facility_id = request.POST.get('facility_id')
        event_date = request.POST.get('event_date')
        guest_count = request.POST.get('guest_count')
        special_requests = request.POST.get('special_requests', '')
        
        try:
            facility = get_object_or_404(Facility, id=facility_id, facility_type='EVENT_VENUE')
            
            # Parse date and create datetime (events are typically full-day)
            event_date_obj = datetime.strptime(event_date, '%Y-%m-%d').date()
            start_datetime = timezone.make_aware(
                datetime.combine(event_date_obj, datetime.min.time().replace(hour=9))
            )
            end_datetime = timezone.make_aware(
                datetime.combine(event_date_obj, datetime.min.time().replace(hour=23))
            )
            
            # Create inquiry
            booking = Booking.objects.create(
                customer=request.user,
                facility=facility,
                booking_type='EVENT',
                start_datetime=start_datetime,
                end_datetime=end_datetime,
                guest_count=int(guest_count),
                special_requests=special_requests,
                status='PENDING'  # Requires admin approval
            )
            
            messages.success(
                request,
                f'Event inquiry submitted! Our team will review your request for {facility.name} '
                f'on {event_date_obj.strftime("%B %d, %Y")} and contact you soon.'
            )
            return redirect('bookings:event_inquiry')
            
        except Exception as e:
            messages.error(request, f'Error submitting inquiry: {str(e)}')
            return redirect('bookings:event_inquiry')
    
    context = {
        'facilities': event_facilities,
    }
    return render(request, 'bookings/event_inquiry.html', context)
