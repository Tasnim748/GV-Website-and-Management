from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('hourly/', views.hourly_booking_view, name='hourly_booking'),
    path('event/', views.event_inquiry_view, name='event_inquiry'),
    path('api/available-slots/', views.get_available_slots, name='available_slots'),
]
