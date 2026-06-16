from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
from datetime import datetime

class SiteSetting(models.Model):
    site_name = models.CharField(max_length=200, default='AJ Poultry Limited')
    site_tagline = models.CharField(max_length=500, default='The Gold Standard of Poultry Flavor')
    logo = models.ImageField(upload_to='settings/', blank=True, null=True)
    favicon = models.ImageField(upload_to='settings/', blank=True, null=True)
    email = models.EmailField(default='ajpoultrys2023@gmail.com')
    phone = models.CharField(max_length=50, default='+254 703 176 492')
    address = models.TextField(default='P.O. Box 1915, Kilifi')
    location = models.CharField(max_length=500, default='Kakuyu village, Weru area, Malindi Constituency, Kilifi County')
    about_text = RichTextField(blank=True)
    mission = RichTextField(blank=True)
    vision = RichTextField(blank=True)
    core_values = RichTextField(blank=True)
    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name

class HeroSlide(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=500, blank=True)
    description = RichTextField(blank=True)
    image = models.ImageField(upload_to='hero/')
    button_text = models.CharField(max_length=50, blank=True)
    button_url = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Hero Slide'
        verbose_name_plural = 'Hero Slides'

    def __str__(self):
        return self.title

class CompanyProfile(models.Model):
    registration_number = models.CharField(max_length=100, default='PVT-5JUE9MZL')
    incorporation_date = models.DateField(default='2023-08-08')
    legal_status = models.TextField(help_text='Legal status of the company')
    shareholding_structure = RichTextField(help_text='Shareholding structure details')
    directors = RichTextField(help_text='Information about directors')
    business_summary = RichTextField(help_text='Business summary')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Company Profile'
        verbose_name_plural = 'Company Profiles'

    def __str__(self):
        return f'AJ Poultry Ltd - {self.incorporation_date}'

class TeamMember(models.Model):
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    bio = RichTextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)  # Make this optional
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Team Member'
        verbose_name_plural = 'Team Members'

    def __str__(self):
        return self.name

class ProductCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = RichTextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text='Font Awesome icon class')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Product Category'
        verbose_name_plural = 'Product Categories'

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = RichTextField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    price = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    unit = models.CharField(max_length=50, blank=True, help_text='e.g., per tray, per kg')
    features = RichTextField(blank=True, help_text='Key features of the product')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            # Ensure uniqueness
            original_slug = self.slug
            counter = 1
            while Product.objects.filter(slug=self.slug).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class ValueAddition(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextField()
    icon = models.CharField(max_length=50, help_text='Font Awesome icon class')
    image = models.ImageField(upload_to='value_addition/', blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Value Addition'
        verbose_name_plural = 'Value Additions'

    def __str__(self):
        return self.title

class Statistic(models.Model):
    CATEGORY_CHOICES = [
        ('layers', 'Layers'),
        ('broilers', 'Broilers'),
        ('general', 'General'),
        ('financial', 'Financial'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='general')
    label = models.CharField(max_length=200)
    value = models.CharField(max_length=100, help_text='The statistic value (can include text like "50,000")')
    suffix = models.CharField(max_length=20, blank=True, help_text='e.g., +, %, birds')
    icon = models.CharField(max_length=50, blank=True, help_text='Font Awesome icon class')
    description = models.TextField(blank=True, help_text='Additional description for the statistic')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Statistic'
        verbose_name_plural = 'Statistics'

    def __str__(self):
        return f"{self.label}: {self.value}"

class ProcessStep(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextField()
    icon = models.CharField(max_length=50, help_text='Font Awesome icon class')
    step_number = models.IntegerField()
    image = models.ImageField(upload_to='process/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['step_number']
        verbose_name = 'Process Step'
        verbose_name_plural = 'Process Steps'

    def __str__(self):
        return f"Step {self.step_number}: {self.title}"

class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = RichTextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question

class GalleryImage(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, help_text='e.g., Eggs, Broilers, Equipment')
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Gallery Image'
        verbose_name_plural = 'Gallery Images'

    def __str__(self):
        return self.title or f'Image {self.id}'

class FinancialProjection(models.Model):
    year = models.IntegerField()
    revenue = models.DecimalField(max_digits=20, decimal_places=2, help_text='Total revenue for the year')
    gross_profit = models.DecimalField(max_digits=20, decimal_places=2)
    net_earnings = models.DecimalField(max_digits=20, decimal_places=2)
    eggs_production = models.IntegerField(help_text='Number of eggs trays', blank=True, null=True)
    broilers_production = models.IntegerField(help_text='Number of broilers produced', blank=True, null=True)
    layers_count = models.IntegerField(help_text='Number of layers', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['year']
        verbose_name = 'Financial Projection'
        verbose_name_plural = 'Financial Projections'

    def __str__(self):
        return f'Projection for {self.year}'

class RiskMitigation(models.Model):
    risk_category = models.CharField(max_length=100)
    risk_description = models.TextField()
    likelihood = models.CharField(max_length=50, choices=[
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ])
    severity = models.CharField(max_length=50, choices=[
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ])
    overall_risk_level = models.CharField(max_length=50, choices=[
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ])
    mitigation_measures = RichTextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Risk Mitigation'
        verbose_name_plural = 'Risk Mitigations'

    def __str__(self):
        return f"{self.risk_category} - {self.risk_description[:50]}"

class SWOT(models.Model):
    TYPE_CHOICES = [
        ('strength', 'Strength'),
        ('weakness', 'Weakness'),
        ('opportunity', 'Opportunity'),
        ('threat', 'Threat'),
    ]
    swot_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    description = RichTextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['swot_type', 'order']
        verbose_name = 'SWOT Item'
        verbose_name_plural = 'SWOT Items'

    def __str__(self):
        return f"{self.get_swot_type_display()}: {self.description[:50]}"

class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200, blank=True)
    company = models.CharField(max_length=200, blank=True)
    content = RichTextField()
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.IntegerField(default=5, choices=[(i, i) for i in range(1, 6)])
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'

    def __str__(self):
        return f"{self.name} - {self.company or 'Customer'}"


class ImpactMetric(models.Model):
    """Model for tracking social and economic impact metrics"""
    METRIC_TYPES = [
        ('employment', 'Employment'),
        ('economic', 'Economic Impact'),
        ('social', 'Social Impact'),
        ('environmental', 'Environmental Impact'),
        ('community', 'Community Development'),
    ]
    
    metric_type = models.CharField(max_length=20, choices=METRIC_TYPES)
    title = models.CharField(max_length=200)
    description = RichTextField()
    current_value = models.CharField(max_length=100, help_text='Current value (e.g., 52+ jobs)')
    target_value = models.CharField(max_length=100, blank=True, help_text='Target value (e.g., 150+ jobs)')
    icon = models.CharField(max_length=50, help_text='Font Awesome icon class')
    color = models.CharField(max_length=20, default='#2d5a3d', help_text='Color for charts')
    percentage = models.IntegerField(default=0, help_text='Progress percentage 0-100')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Impact Metric'
        verbose_name_plural = 'Impact Metrics'

    def __str__(self):
        return f"{self.title} - {self.current_value}"

class CommunityImpact(models.Model):
    """Model for community impact stories and case studies"""
    title = models.CharField(max_length=200)
    description = RichTextField()
    image = models.ImageField(upload_to='community/', blank=True, null=True)
    impact_category = models.CharField(max_length=100, choices=[
        ('employment', 'Employment'),
        ('education', 'Education & Training'),
        ('health', 'Health & Nutrition'),
        ('economy', 'Local Economy'),
        ('environment', 'Environment'),
        ('women_empowerment', 'Women Empowerment'),
        ('youth', 'Youth Development'),
    ])
    beneficiary_count = models.CharField(max_length=50, blank=True)
    location = models.CharField(max_length=200, blank=True)
    date = models.DateField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Community Impact'
        verbose_name_plural = 'Community Impacts'

    def __str__(self):
        return self.title