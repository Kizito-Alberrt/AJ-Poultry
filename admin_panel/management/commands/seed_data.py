from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from core.models import *
from datetime import date
import json

class Command(BaseCommand):
    help = 'Seed initial data for AJ Poultry website'

    def handle(self, *args, **options):
        self.stdout.write('Seeding initial data...')
        
        # Create Site Settings
        settings, created = SiteSetting.objects.get_or_create(
            site_name='AJ Poultry Limited',
            defaults={
                'site_tagline': 'The Gold Standard of Poultry Flavor',
                'email': 'ajpoultrys2023@gmail.com',
                'phone': '+254 703 176 492',
                'address': 'P.O. Box 1915, Kilifi',
                'location': 'Kakuyu village, Weru area, Malindi Constituency, Kilifi County',
                'mission': 'To adopt commercially oriented, innovative and modern poultry production supply chains.',
                'vision': 'To be a premier poultry farm in Kilifi County and beyond.'
            }
        )
        self.stdout.write('✅ Site settings created')

        # Create Hero Slides
        hero_data = [
            {'title': 'Welcome to AJ Poultry', 'subtitle': 'The Gold Standard of Poultry Flavor', 'order': 0},
            {'title': 'Premium Poultry Products', 'subtitle': 'From our farm to your table', 'order': 1},
            {'title': 'Sustainable Farming', 'subtitle': 'Committed to quality and sustainability', 'order': 2},
        ]
        for data in hero_data:
            slide, created = HeroSlide.objects.get_or_create(
                title=data['title'],
                defaults={
                    'subtitle': data['subtitle'],
                    'order': data['order'],
                    'is_active': True
                }
            )
        self.stdout.write('✅ Hero slides created')

        # Create Statistics
        stats_data = [
            {'label': 'Layers', 'value': '50,000+', 'category': 'layers', 'icon': 'fas fa-egg', 'order': 0},
            {'label': 'Broilers', 'value': '20,000+', 'category': 'broilers', 'icon': 'fas fa-drumstick-bite', 'order': 1},
            {'label': 'Acres of Land', 'value': '13', 'category': 'general', 'icon': 'fas fa-map', 'order': 2},
            {'label': 'Direct Employment', 'value': '52+', 'category': 'general', 'icon': 'fas fa-users', 'order': 3},
            {'label': 'Target Layers', 'value': '300,000', 'suffix': '+', 'category': 'layers', 'icon': 'fas fa-chart-line', 'order': 4},
            {'label': 'Target Broilers', 'value': '80,000', 'suffix': '+', 'category': 'broilers', 'icon': 'fas fa-chart-line', 'order': 5},
        ]
        for data in stats_data:
            stat, created = Statistic.objects.get_or_create(
                label=data['label'],
                defaults={
                    'value': data['value'],
                    'suffix': data.get('suffix', ''),
                    'category': data['category'],
                    'icon': data['icon'],
                    'order': data['order'],
                    'is_active': True
                }
            )
        self.stdout.write('✅ Statistics created')

        # Create Value Additions
        value_data = [
            {'title': 'Egg Production', 'icon': 'fas fa-egg', 'order': 0},
            {'title': 'Broiler Production', 'icon': 'fas fa-drumstick', 'order': 1},
            {'title': 'Egg Processing', 'icon': 'fas fa-flask', 'order': 2},
            {'title': 'Eggshell Flour', 'icon': 'fas fa-powder', 'order': 3},
        ]
        for data in value_data:
            va, created = ValueAddition.objects.get_or_create(
                title=data['title'],
                defaults={
                    'icon': data['icon'],
                    'order': data['order'],
                    'is_active': True,
                    'description': f'<p>High-quality {data["title"].lower()} processing and value addition.</p>'
                }
            )
        self.stdout.write('✅ Value additions created')

        # Create Product Categories
        categories = [
            {'name': 'Eggs', 'slug': 'eggs', 'icon': 'fa-egg'},
            {'name': 'Broilers', 'slug': 'broilers', 'icon': 'fa-drumstick-bite'},
            {'name': 'Processed Products', 'slug': 'processed', 'icon': 'fa-flask'},
        ]
        for data in categories:
            cat, created = ProductCategory.objects.get_or_create(
                slug=data['slug'],
                defaults={
                    'name': data['name'],
                    'icon': data['icon'],
                    'is_active': True
                }
            )
        self.stdout.write('✅ Product categories created')

        # Create Products
        products = [
            {'name': 'Premium Eggs', 'category': 'eggs', 'price': 390, 'unit': 'per tray'},
            {'name': 'Broiler Meat', 'category': 'broilers', 'price': 420, 'unit': 'per kg'},
            {'name': 'Eggshell Flour', 'category': 'processed', 'price': 200, 'unit': 'per kg'},
        ]
        for data in products:
            cat = ProductCategory.objects.get(slug=data['category'])
            product, created = Product.objects.get_or_create(
                name=data['name'],
                defaults={
                    'category': cat,
                    'price': data['price'],
                    'unit': data['unit'],
                    'is_active': True,
                    'description': f'<p>High-quality {data["name"]} from AJ Poultry.</p>'
                }
            )
        self.stdout.write('✅ Products created')

        # Create Company Profile
        profile, created = CompanyProfile.objects.get_or_create(
            registration_number='PVT-5JUE9MZL',
            defaults={
                'incorporation_date': date(2023, 8, 8),
                'legal_status': '<p>AJ Poultry Ltd is a legally registered and incorporated company under the laws of Kenya, the Companies Act, 2015.</p>',
                'shareholding_structure': '<ul><li><strong>Selina Sidi Kalume</strong> - Director/Shareholder - 600 shares</li><li><strong>Farida Karisa Katana</strong> - Director/Shareholder - 200 shares</li><li><strong>Karisa Kalume Karisa</strong> - Director/Shareholder - 200 shares</li></ul>',
                'business_summary': '<p>AJ Poultry Ltd is a dynamic and forward-thinking poultry farming venture founded by three dedicated family members. Situated in the heart of Weru, Malindi Constituency, Kilifi County, Kenya, the company specializes in the production of high-quality layers and broilers.</p>'
            }
        )
        self.stdout.write('✅ Company profile created')

        # Create Team Members
        team_data = [
            {'name': 'Selina Sidi Kalume', 'position': 'Director/Shareholder'},
            {'name': 'Farida Karisa Katana', 'position': 'Director/Shareholder'},
            {'name': 'Karisa Kalume Karisa', 'position': 'Director/Shareholder'},
        ]
        for data in team_data:
            member, created = TeamMember.objects.get_or_create(
                name=data['name'],
                defaults={
                    'position': data['position'],
                    'is_active': True,
                    'bio': f'<p>Experienced professional in poultry farming and business management.</p>'
                }
            )
        self.stdout.write('✅ Team members created')

        # Create Financial Projections
        financial_data = [
            {'year': 1, 'revenue': 259740000, 'gross_profit': 34053492, 'net_earnings': -28334636},
            {'year': 2, 'revenue': 425040000, 'gross_profit': 94243737, 'net_earnings': 34107986},
            {'year': 3, 'revenue': 689040000, 'gross_profit': 154655892, 'net_earnings': 64443772},
            {'year': 4, 'revenue': 877140000, 'gross_profit': 248876643, 'net_earnings': 128475826},
            {'year': 5, 'revenue': 985740000, 'gross_profit': 293012598, 'net_earnings': 159054978},
        ]
        for data in financial_data:
            fp, created = FinancialProjection.objects.get_or_create(
                year=data['year'],
                defaults={
                    'revenue': data['revenue'],
                    'gross_profit': data['gross_profit'],
                    'net_earnings': data['net_earnings'],
                }
            )
        self.stdout.write('✅ Financial projections created')

        # Create FAQs
        faq_data = [
            {'question': 'What breeds of layers do you use?', 'order': 0},
            {'question': 'Where do you source your day-old chicks?', 'order': 1},
            {'question': 'What is your production capacity?', 'order': 2},
        ]
        for data in faq_data:
            faq, created = FAQ.objects.get_or_create(
                question=data['question'],
                defaults={
                    'answer': f'<p>AJ Poultry is committed to providing high-quality products. {data["question"]}</p>',
                    'order': data['order'],
                    'is_active': True
                }
            )
        self.stdout.write('✅ FAQs created')

        self.stdout.write(self.style.SUCCESS('✅ Seeding complete!'))