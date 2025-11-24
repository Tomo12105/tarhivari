from django.shortcuts import render
from .models import CompanyInfo, Service, PortfolioProject


def index(request):
    company = CompanyInfo.load()
    services = Service.objects.filter(is_active=True)
    projects = PortfolioProject.objects.all()[:6]

    context = {
        'company': company,
        'services': services,
        'projects': projects,
    }
    return render(request, 'core/index.html', context)
