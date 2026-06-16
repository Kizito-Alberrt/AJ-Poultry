from django import forms
from core.models import *

class SiteSettingForm(forms.ModelForm):
    class Meta:
        model = SiteSetting
        fields = '__all__'
        widgets = {
            'about_text': forms.Textarea(attrs={'rows': 5}),
            'mission': forms.Textarea(attrs={'rows': 4}),
            'vision': forms.Textarea(attrs={'rows': 4}),
            'core_values': forms.Textarea(attrs={'rows': 4}),
        }

class HeroSlideForm(forms.ModelForm):
    class Meta:
        model = HeroSlide
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class StatisticForm(forms.ModelForm):
    class Meta:
        model = Statistic
        fields = '__all__'

class ImpactMetricForm(forms.ModelForm):
    class Meta:
        model = ImpactMetric
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
        }

class CommunityImpactForm(forms.ModelForm):
    class Meta:
        model = CommunityImpact
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
        }