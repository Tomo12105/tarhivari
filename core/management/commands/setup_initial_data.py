from django.core.management.base import BaseCommand
from core.models import Service, CompanyInfo


class Command(BaseCommand):
    help = 'Setup initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Setting up initial data...'))
        
        company = CompanyInfo.load()
        self.stdout.write(self.style.SUCCESS(f'Company: {company.company_name}'))
        
        services = [
            ('Legare', 'Documentele legate se depozitează în cutii de arhivare.', 1),
            ('Ordonare', 'Ordonarea se face pe compartimente si termene de păstrare.', 2),
            ('Inventariere', 'Inventarele pe ani si termene de păstrare, in format fizic si electronic.', 3),
            ('Selectionare', 'Eliminarea documentelor cu termen de păstrare depasit, in vederea distrugerii.', 4)
        ]
        
        for title, desc, order in services:
            service, created = Service.objects.get_or_create(
                title=title,
                defaults={'description': desc, 'display_order': order}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created: {service.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Exists: {service.title}'))
        
        self.stdout.write(self.style.SUCCESS('Setup complete!'))
