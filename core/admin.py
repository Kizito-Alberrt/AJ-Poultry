from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import *

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'email', 'phone']
    fieldsets = (
        ('Basic Information', {
            'fields': ('site_name', 'site_tagline', 'logo', 'favicon')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address', 'location')
        }),
        ('Content', {
            'fields': ('about_text', 'mission', 'vision', 'core_values')
        }),
        ('Social Media', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'youtube_url')
        }),
    )

@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']

@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'incorporation_date']

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'order', 'is_active']
    list_editable = ['order', 'is_active']

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'unit', 'is_active']
    list_editable = ['price', 'unit', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['category', 'is_active']

@admin.register(ValueAddition)
class ValueAdditionAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']

@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ['label', 'value', 'category', 'order', 'is_active']
    list_editable = ['value', 'order', 'is_active']
    list_filter = ['category', 'is_active']

@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ['step_number', 'title', 'is_active']
    list_editable = ['is_active']

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'order', 'is_active']
    list_editable = ['order', 'is_active']

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']

@admin.register(FinancialProjection)
class FinancialProjectionAdmin(admin.ModelAdmin):
    list_display = ['year', 'revenue', 'gross_profit', 'net_earnings']
    list_filter = ['year']

@admin.register(RiskMitigation)
class RiskMitigationAdmin(admin.ModelAdmin):
    list_display = ['risk_category', 'likelihood', 'severity', 'overall_risk_level', 'is_active']
    list_editable = ['is_active']
    list_filter = ['risk_category', 'likelihood', 'severity', 'overall_risk_level']

@admin.register(SWOT)
class SWOTAdmin(admin.ModelAdmin):
    list_display = ['swot_type', 'description_short', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['swot_type', 'is_active']
    
    def description_short(self, obj):
        return obj.description[:100] + '...' if len(obj.description) > 100 else obj.description
    description_short.short_description = 'Description'

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'company', 'rating', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active', 'rating']