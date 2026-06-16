from django.shortcuts import render
from django.views.generic import TemplateView
from .models import *

class HomeView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hero_slides'] = HeroSlide.objects.filter(is_active=True)
        context['statistics'] = Statistic.objects.filter(is_active=True)
        context['value_additions'] = ValueAddition.objects.filter(is_active=True)
        context['products'] = Product.objects.filter(is_active=True)[:6]
        context['testimonials'] = Testimonial.objects.filter(is_active=True)
        context['faqs'] = FAQ.objects.filter(is_active=True)[:6]
        context['gallery_images'] = GalleryImage.objects.filter(is_active=True)[:8]
        context['process_steps'] = ProcessStep.objects.filter(is_active=True)
        return context

class AboutView(TemplateView):
    template_name = 'core/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['company_profile'] = CompanyProfile.objects.first()
        context['team_members'] = TeamMember.objects.filter(is_active=True)
        context['statistics'] = Statistic.objects.filter(is_active=True)
        return context

class ProductsView(TemplateView):
    template_name = 'core/products.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProductCategory.objects.filter(is_active=True)
        context['products'] = Product.objects.filter(is_active=True)
        return context

class GalleryView(TemplateView):
    template_name = 'core/gallery.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['gallery_images'] = GalleryImage.objects.filter(is_active=True)
        context['categories'] = GalleryImage.objects.filter(is_active=True).values_list('category', flat=True).distinct()
        return context

class ContactView(TemplateView):
    template_name = 'core/contact.html'


class FinancialView(TemplateView):
    template_name = 'core/financial.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['impact_metrics'] = ImpactMetric.objects.filter(is_active=True)
        context['community_stories'] = CommunityImpact.objects.filter(is_active=True)
        context['projections'] = FinancialProjection.objects.all().order_by('year')
        return context