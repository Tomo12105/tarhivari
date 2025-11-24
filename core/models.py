from django.db import models
from django.core.validators import RegexValidator
from PIL import Image
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
import sys


class CompanyInfo(models.Model):
    company_name = models.CharField(max_length=200, default='Tomodan Ioan Zeno PFA', verbose_name='Nume Companie')
    cui = models.CharField(max_length=50, default='35028314', verbose_name='CUI')
    email = models.EmailField(default='tomozenodan@yahoo.com', verbose_name='E-Mail')
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Format: '+40755464085'")
    phone = models.CharField(validators=[phone_regex], max_length=17, default='+40755464085', verbose_name='Telefon')
    location = models.CharField(max_length=200, default='Brad, Județul Hunedoara, România', verbose_name='Locație')
    about_title = models.CharField(max_length=200, default='Cine suntem?', verbose_name='Titlu Despre')
    about_text = models.TextField(default='Înființată de peste un deceniu, compania noastră a adunat o experiență vastă în domeniul arhivelor. Cu fiecare client fericit, fiecare transformare a unei arhive și fiecare lucrare dusă la bun sfârșit am reușit să perfecționăm serviciile noastre și să le implementăm în toată regiunea.', verbose_name='Text Despre')
    authorized_by = models.CharField(max_length=200, default='ARHIVELE NAȚIONALE', verbose_name='Autorizat De')
    seap_text = models.CharField(max_length=200, default='OFERTĂ DETALIATĂ DISPONIBILĂ PE: SEAP', verbose_name='Text SEAP')
    portfolio_title = models.CharField(max_length=200, default='Lucrări Anterioare', verbose_name='Titlu Portofoliu')
    portfolio_subtitle = models.CharField(max_length=300, default='Aici poți vedea seturi de poze "Before and After" de la cele mai semnificative transformări.', verbose_name='Subtitlu Portofoliu')
    contact_title = models.CharField(max_length=200, default='Hai să lucrăm împreună!', verbose_name='Titlu Contact')
    footer_text = models.CharField(max_length=200, default='©2025 TOMODAN IOAN ZENO PFA', verbose_name='Text Footer')

    class Meta:
        verbose_name = 'Informații Companie'
        verbose_name_plural = 'Informații Companie'

    def __str__(self):
        return self.company_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


class Service(models.Model):
    title = models.CharField(max_length=100, verbose_name='Titlu Serviciu')
    description = models.TextField(verbose_name='Descriere')
    display_order = models.IntegerField(default=0, verbose_name='Ordine Afișare')
    is_active = models.BooleanField(default=True, verbose_name='Activ')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Data Creării')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Data Actualizării')

    class Meta:
        verbose_name = 'Serviciu'
        verbose_name_plural = 'Servicii'
        ordering = ['display_order', 'title']

    def __str__(self):
        return self.title


class PortfolioProject(models.Model):
    PROJECT_TYPES = [
        ('liceu', 'Liceu'),
        ('primarie', 'Primărie'),
        ('spital', 'Spital'),
        ('alte', 'Alte'),
    ]

    title = models.CharField(max_length=100, verbose_name='Titlu Proiect')
    project_type = models.CharField(max_length=50, choices=PROJECT_TYPES, default='alte', verbose_name='Tip Proiect')
    before_image = models.ImageField(upload_to='portfolio/before/', verbose_name='Imagine Înainte')
    after_image = models.ImageField(upload_to='portfolio/after/', verbose_name='Imagine După')
    description = models.TextField(blank=True, verbose_name='Descriere')
    display_order = models.IntegerField(default=0, verbose_name='Ordine Afișare')
    is_featured = models.BooleanField(default=False, verbose_name='Proiect Destacat')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Data Adăugării')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Data Actualizării')

    class Meta:
        verbose_name = 'Proiect Portofoliu'
        verbose_name_plural = 'Proiecte Portofoliu'
        ordering = ['-is_featured', 'display_order', '-created_at']

    def __str__(self):
        return f"{self.title} - {self.get_project_type_display()}"

    def save(self, *args, **kwargs):
        if self.before_image:
            self.before_image = self.compress_image(self.before_image)
        if self.after_image:
            self.after_image = self.compress_image(self.after_image)
        super().save(*args, **kwargs)

    @staticmethod
    def compress_image(image, max_width=1200, quality=85):
        try:
            img = Image.open(image)
            
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'RGBA':
                    background.paste(img, mask=img.split()[-1])
                else:
                    background.paste(img)
                img = background
            
            if img.width > max_width:
                ratio = max_width / img.width
                new_height = int(img.height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            output = BytesIO()
            img.save(output, format='JPEG', quality=quality, optimize=True)
            output.seek(0)
            
            return InMemoryUploadedFile(
                output,
                'ImageField',
                f"{image.name.split('.')[0]}.jpg",
                'image/jpeg',
                sys.getsizeof(output),
                None
            )
        except Exception:
            return image
