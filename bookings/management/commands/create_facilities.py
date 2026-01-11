from django.core.management.base import BaseCommand
from bookings.models import Facility


class Command(BaseCommand):
    help = 'Create sample facilities for Greenvill Outdoors'

    def handle(self, *args, **kwargs):
        facilities_data = [
            {
                'name': 'Football Turf 5-A-Side',
                'slug': 'football-turf-5-a-side',
                'facility_type': 'HOURLY_SPORT',
                'hourly_rate': 2000.00,
                'capacity': 14,
                'description': 'Professional-grade artificial turf for 5-a-side and 7-a-side matches. Perfect for football enthusiasts. Available for hourly bookings.',
            },
            {
                'name': 'Swimming Pool',
                'slug': 'swimming-pool',
                'facility_type': 'HOURLY_SPORT',
                'hourly_rate': 1500.00,
                'capacity': 30,
                'description': 'Crystal-clear outdoor pool with changing facilities. Perfect for family fun, pool parties, and swimming practice. Available for hourly bookings.',
            },
            {
                'name': 'Natural Field',
                'slug': 'natural-field',
                'facility_type': 'EVENT_VENUE',
                'hourly_rate': None,
                'capacity': 500,
                'description': 'Sprawling green field surrounded by natural beauty. Ideal for weddings, corporate events, and large gatherings. Custom pricing based on your event requirements.',
            },
            {
                'name': 'Party Shades',
                'slug': 'party-shades',
                'facility_type': 'EVENT_VENUE',
                'hourly_rate': None,
                'capacity': 50,
                'description': 'Covered outdoor area perfect for birthday parties, BBQs, and intimate celebrations. Custom pricing based on your event requirements.',
            },
        ]

        created_count = 0
        for facility_data in facilities_data:
            facility, created = Facility.objects.get_or_create(
                slug=facility_data['slug'],
                defaults=facility_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created facility: {facility.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⚠ Facility already exists: {facility.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n✅ Done! Created {created_count} new facilities.')
        )
