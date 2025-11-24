from django.contrib import admin
from django.utils.html import format_html
from .models import CompanyInfo, Service, PortfolioProject


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Informații Contact', {
            'fields': ('company_name', 'cui', 'email', 'phone', 'location'),
        }),
        ('Secțiunea Despre', {
            'fields': ('about_title', 'about_text', 'authorized_by')
        }),
        ('Secțiunea Servicii', {
            'fields': ('seap_text',)
        }),
        ('Secțiunea Portofoliu', {
            'fields': ('portfolio_title', 'portfolio_subtitle')
        }),
        ('Contact & Footer', {
            'fields': ('contact_title', 'footer_text')
        }),
    )

    def has_add_permission(self, request):
        return not CompanyInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_order', 'is_active', 'created_at')
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('display_order', 'title')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informații Serviciu', {
            'fields': ('title', 'description')
        }),
        ('Setări Afișare', {
            'fields': ('display_order', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PortfolioProject)
class PortfolioProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'project_type', 'image_preview', 'is_featured', 'display_order', 'created_at')
    list_editable = ('is_featured', 'display_order')
    list_filter = ('project_type', 'is_featured', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('-is_featured', 'display_order', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['make_featured', 'remove_featured']
    
    def image_preview(self, obj):
        if obj.before_image and obj.after_image:
            return format_html(
                '<div style="display:flex;gap:5px;">'
                '<img src="{}" style="width:40px;height:40px;object-fit:cover;border-radius:4px;border:1px solid #ddd;"/>'
                '<img src="{}" style="width:40px;height:40px;object-fit:cover;border-radius:4px;border:1px solid #ddd;"/>'
                '</div>',
                obj.before_image.url, obj.after_image.url
            )
        return '-'
    image_preview.short_description = 'Preview'
    
    def make_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f"{updated} proiecte marcate ca destacate.")
    make_featured.short_description = "Marchează ca destacat"
    
    def remove_featured(self, request, queryset):
        updated = queryset.update(is_featured=False)
        self.message_user(request, f"{updated} proiecte eliminate din destacate.")
    remove_featured.short_description = "Elimină din destacate"

    fieldsets = (
        ('Informații Proiect', {
            'fields': ('title', 'project_type', 'description')
        }),
        ('Imagini Before & After', {
            'fields': ('before_image', 'after_image'),
        }),
        ('Setări Afișare', {
            'fields': ('is_featured', 'display_order')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
