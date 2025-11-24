from django.core.management.base import BaseCommand
from core.models import Service, CompanyInfo


class Command(BaseCommand):
    help = 'Setup initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Setting up initial data...\n'))
        
        company = CompanyInfo.load()
        self.stdout.write(self.style.SUCCESS(f'✓ Company: {company.company_name}'))
        
        services_data = [
            {
                'title': 'Legare',
                'description': 'Documentele legate se depozitează în cutii de arhivare.',
                'order': 1
            },
            {
                'title': 'Ordonare',
                'description': 'Ordonarea se face pe compartimente si termene de păstrare.',
                'order': 2
            },
            {
                'title': 'Inventariere',
                'description': 'Inventarele pe ani şi termene de păstrare, În format fizic şi electronic.',
                'order': 3
            },
            {
                'title': 'Selecţionare',
                'description': 'Eliminarea documentelor cu termen de păstrare depășit, în vederea distrugerii.',
                'order': 4
            }
        ]
        
        for service_data in services_
            service, created = Service.objects.get_or_create(
                title=service_data['title'],
                defaults={
                    'description': service_data['description'],
                    'display_order': service_data['order']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {service.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'○ Exists: {service.title}'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Setup complete!\n'))
