from django.core.management.base import BaseCommand
from api.models import Clinic


class Command(BaseCommand):
    help = 'Seed initial data (clinics)'

    def handle(self, *args, **options):
        clinics = ['Downtown Dental', 'Riverside Smiles', 'Hillside Family Dental']
        
        for name in clinics:
            clinic, created = Clinic.objects.get_or_create(name=name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created clinic: {name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Clinic already exists: {name}'))
        
        self.stdout.write(self.style.SUCCESS('Data seeding completed!'))



