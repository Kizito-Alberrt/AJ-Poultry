from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, View
from django.contrib import messages
from django.http import JsonResponse
from core.models import *
from .forms import *
import json

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hero_slides_count'] = HeroSlide.objects.count()
        context['statistics_count'] = Statistic.objects.count()
        context['products_count'] = Product.objects.count()
        context['team_count'] = TeamMember.objects.count()
        context['gallery_count'] = GalleryImage.objects.count()
        context['financial_count'] = FinancialProjection.objects.count()
        context['faqs_count'] = FAQ.objects.count()
        context['testimonials_count'] = Testimonial.objects.count()
        context['recent_hero_slides'] = HeroSlide.objects.all()[:5]
        context['recent_statistics'] = Statistic.objects.all()[:5]
        return context

class SettingsView(LoginRequiredMixin, View):
    def get(self, request):
        settings = SiteSetting.objects.first()
        form = SiteSettingForm(instance=settings)
        return render(request, 'admin_panel/settings.html', {'form': form})
    
    def post(self, request):
        settings = SiteSetting.objects.first()
        form = SiteSettingForm(request.POST, request.FILES, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully!')
            return redirect('admin_settings')
        return render(request, 'admin_panel/settings.html', {'form': form})

# Hero Slides CRUD
class HeroSlidesView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/hero_slides.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['slides'] = HeroSlide.objects.all()
        context['form'] = HeroSlideForm()
        return context
    
    def post(self, request):
        form = HeroSlideForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Hero slide added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_hero_slides')

class HeroSlideEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        slide = get_object_or_404(HeroSlide, pk=pk)
        form = HeroSlideForm(instance=slide)
        return render(request, 'admin_panel/hero_slide_edit.html', {'form': form, 'slide': slide})
    
    def post(self, request, pk):
        slide = get_object_or_404(HeroSlide, pk=pk)
        form = HeroSlideForm(request.POST, request.FILES, instance=slide)
        if form.is_valid():
            form.save()
            messages.success(request, 'Hero slide updated successfully!')
            return redirect('admin_hero_slides')
        return render(request, 'admin_panel/hero_slide_edit.html', {'form': form, 'slide': slide})

class HeroSlideDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        slide = get_object_or_404(HeroSlide, pk=pk)
        slide.delete()
        messages.success(request, 'Hero slide deleted successfully!')
        return JsonResponse({'success': True})

# Statistics CRUD
class StatisticsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/statistics.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statistics'] = Statistic.objects.all()
        context['form'] = StatisticForm()
        return context
    
    def post(self, request):
        form = StatisticForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Statistic added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_statistics')

class StatisticEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        stat = get_object_or_404(Statistic, pk=pk)
        form = StatisticForm(instance=stat)
        return render(request, 'admin_panel/statistic_edit.html', {'form': form, 'stat': stat})
    
    def post(self, request, pk):
        stat = get_object_or_404(Statistic, pk=pk)
        form = StatisticForm(request.POST, instance=stat)
        if form.is_valid():
            form.save()
            messages.success(request, 'Statistic updated successfully!')
            return redirect('admin_statistics')
        return render(request, 'admin_panel/statistic_edit.html', {'form': form, 'stat': stat})

class StatisticDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        stat = get_object_or_404(Statistic, pk=pk)
        stat.delete()
        messages.success(request, 'Statistic deleted successfully!')
        return JsonResponse({'success': True})

# Products CRUD
class ProductsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/products.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.all()
        context['form'] = ProductForm()
        context['categories'] = ProductCategory.objects.all()
        return context
    
    def post(self, request):
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_products')

class ProductEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        form = ProductForm(instance=product)
        return render(request, 'admin_panel/product_edit.html', {'form': form, 'product': product})
    
    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('admin_products')
        return render(request, 'admin_panel/product_edit.html', {'form': form, 'product': product})

class ProductDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return JsonResponse({'success': True})

# Team CRUD
class TeamView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/team.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team_members'] = TeamMember.objects.all()
        context['form'] = TeamMemberForm()
        return context
    
    def post(self, request):
        form = TeamMemberForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team member added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_team')

class TeamEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        member = get_object_or_404(TeamMember, pk=pk)
        form = TeamMemberForm(instance=member)
        return render(request, 'admin_panel/team_edit.html', {'form': form, 'member': member})
    
    def post(self, request, pk):
        member = get_object_or_404(TeamMember, pk=pk)
        form = TeamMemberForm(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team member updated successfully!')
            return redirect('admin_team')
        return render(request, 'admin_panel/team_edit.html', {'form': form, 'member': member})

class TeamDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        member = get_object_or_404(TeamMember, pk=pk)
        member.delete()
        messages.success(request, 'Team member deleted successfully!')
        return JsonResponse({'success': True})

# Gallery CRUD
class GalleryView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/gallery.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['gallery_images'] = GalleryImage.objects.all()
        context['form'] = GalleryImageForm()
        return context
    
    def post(self, request):
        form = GalleryImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gallery image added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_gallery')

class GalleryEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        image = get_object_or_404(GalleryImage, pk=pk)
        form = GalleryImageForm(instance=image)
        return render(request, 'admin_panel/gallery_edit.html', {'form': form, 'image': image})
    
    def post(self, request, pk):
        image = get_object_or_404(GalleryImage, pk=pk)
        form = GalleryImageForm(request.POST, request.FILES, instance=image)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gallery image updated successfully!')
            return redirect('admin_gallery')
        return render(request, 'admin_panel/gallery_edit.html', {'form': form, 'image': image})

class GalleryDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        image = get_object_or_404(GalleryImage, pk=pk)
        image.delete()
        messages.success(request, 'Gallery image deleted successfully!')
        return JsonResponse({'success': True})

# Financial CRUD
class FinancialView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/financial.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projections'] = FinancialProjection.objects.all()
        context['form'] = FinancialProjectionForm()
        return context
    
    def post(self, request):
        form = FinancialProjectionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Financial projection added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_financial')

class FinancialEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        projection = get_object_or_404(FinancialProjection, pk=pk)
        form = FinancialProjectionForm(instance=projection)
        return render(request, 'admin_panel/financial_edit.html', {'form': form, 'projection': projection})
    
    def post(self, request, pk):
        projection = get_object_or_404(FinancialProjection, pk=pk)
        form = FinancialProjectionForm(request.POST, instance=projection)
        if form.is_valid():
            form.save()
            messages.success(request, 'Financial projection updated successfully!')
            return redirect('admin_financial')
        return render(request, 'admin_panel/financial_edit.html', {'form': form, 'projection': projection})

class FinancialDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        projection = get_object_or_404(FinancialProjection, pk=pk)
        projection.delete()
        messages.success(request, 'Financial projection deleted successfully!')
        return JsonResponse({'success': True})

# FAQs CRUD
class FAQsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/faqs.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['faqs'] = FAQ.objects.all()
        context['form'] = FAQForm()
        return context
    
    def post(self, request):
        form = FAQForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'FAQ added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_faqs')

class FAQEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        faq = get_object_or_404(FAQ, pk=pk)
        form = FAQForm(instance=faq)
        return render(request, 'admin_panel/faq_edit.html', {'form': form, 'faq': faq})
    
    def post(self, request, pk):
        faq = get_object_or_404(FAQ, pk=pk)
        form = FAQForm(request.POST, instance=faq)
        if form.is_valid():
            form.save()
            messages.success(request, 'FAQ updated successfully!')
            return redirect('admin_faqs')
        return render(request, 'admin_panel/faq_edit.html', {'form': form, 'faq': faq})

class FAQDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        faq = get_object_or_404(FAQ, pk=pk)
        faq.delete()
        messages.success(request, 'FAQ deleted successfully!')
        return JsonResponse({'success': True})

# Testimonials CRUD
class TestimonialsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/testimonials.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['testimonials'] = Testimonial.objects.all()
        context['form'] = TestimonialForm()
        return context
    
    def post(self, request):
        form = TestimonialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Testimonial added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_testimonials')

class TestimonialEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        testimonial = get_object_or_404(Testimonial, pk=pk)
        form = TestimonialForm(instance=testimonial)
        return render(request, 'admin_panel/testimonial_edit.html', {'form': form, 'testimonial': testimonial})
    
    def post(self, request, pk):
        testimonial = get_object_or_404(Testimonial, pk=pk)
        form = TestimonialForm(request.POST, request.FILES, instance=testimonial)
        if form.is_valid():
            form.save()
            messages.success(request, 'Testimonial updated successfully!')
            return redirect('admin_testimonials')
        return render(request, 'admin_panel/testimonial_edit.html', {'form': form, 'testimonial': testimonial})

class TestimonialDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        testimonial = get_object_or_404(Testimonial, pk=pk)
        testimonial.delete()
        messages.success(request, 'Testimonial deleted successfully!')
        return JsonResponse({'success': True})

# SWOT CRUD
class SWOTView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/swot.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['swot_items'] = SWOT.objects.all()
        context['form'] = SWOTForm()
        return context
    
    def post(self, request):
        form = SWOTForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'SWOT item added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_swot')

class SWOTEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        swot = get_object_or_404(SWOT, pk=pk)
        form = SWOTForm(instance=swot)
        return render(request, 'admin_panel/swot_edit.html', {'form': form, 'swot': swot})
    
    def post(self, request, pk):
        swot = get_object_or_404(SWOT, pk=pk)
        form = SWOTForm(request.POST, instance=swot)
        if form.is_valid():
            form.save()
            messages.success(request, 'SWOT item updated successfully!')
            return redirect('admin_swot')
        return render(request, 'admin_panel/swot_edit.html', {'form': form, 'swot': swot})

class SWOTDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        swot = get_object_or_404(SWOT, pk=pk)
        swot.delete()
        messages.success(request, 'SWOT item deleted successfully!')
        return JsonResponse({'success': True})

# Risks CRUD
class RisksView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/risks.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['risks'] = RiskMitigation.objects.all()
        context['form'] = RiskMitigationForm()
        return context
    
    def post(self, request):
        form = RiskMitigationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Risk item added successfully!')
        else:
            messages.error(request, 'Please correct the errors below.')
        return redirect('admin_risks')

class RiskEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        risk = get_object_or_404(RiskMitigation, pk=pk)
        form = RiskMitigationForm(instance=risk)
        return render(request, 'admin_panel/risk_edit.html', {'form': form, 'risk': risk})
    
    def post(self, request, pk):
        risk = get_object_or_404(RiskMitigation, pk=pk)
        form = RiskMitigationForm(request.POST, instance=risk)
        if form.is_valid():
            form.save()
            messages.success(request, 'Risk item updated successfully!')
            return redirect('admin_risks')
        return render(request, 'admin_panel/risk_edit.html', {'form': form, 'risk': risk})

class RiskDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        risk = get_object_or_404(RiskMitigation, pk=pk)
        risk.delete()
        messages.success(request, 'Risk item deleted successfully!')
        return JsonResponse({'success': True})


class ImpactView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/impact.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['impact_metrics'] = ImpactMetric.objects.all()
        context['community_stories'] = CommunityImpact.objects.all()
        context['form'] = ImpactMetricForm()
        context['story_form'] = CommunityImpactForm()
        return context
    
    def get(self, request, *args, **kwargs):
        if request.GET.get('format') == 'json':
            metrics = ImpactMetric.objects.filter(is_active=True)
            data = [{
                'title': m.title,
                'percentage': m.percentage,
                'color': m.color,
                'current_value': m.current_value,
                'target_value': m.target_value
            } for m in metrics]
            return JsonResponse(data, safe=False)
        return super().get(request, *args, **kwargs)
    
    def post(self, request):
        if 'metric' in request.POST:
            form = ImpactMetricForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Impact metric added successfully!')
            else:
                messages.error(request, 'Please correct the errors below.')
        elif 'story' in request.POST:
            form = CommunityImpactForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, 'Community story added successfully!')
            else:
                messages.error(request, 'Please correct the errors below.')
        return redirect('admin_impact')