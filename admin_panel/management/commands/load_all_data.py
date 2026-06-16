from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from core.models import *
from datetime import datetime, date
import json
import os
from io import BytesIO
from PIL import Image
from django.conf import settings

class Command(BaseCommand):
    help = 'Load all data from the business proposal into the website'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 Starting AJ Poultry Data Import...'))
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        self.clear_existing_data()
        
        # Import all data
        self.create_site_settings()
        self.create_hero_slides()
        self.create_statistics()
        self.create_value_additions()
        self.create_product_categories()
        self.create_products()
        self.create_company_profile()
        self.create_team_members()
        self.create_financial_projections()
        self.create_process_steps()
        self.create_faqs()
        self.create_swot_items()
        self.create_risk_mitigations()
        self.create_testimonials()
        self.create_gallery_images()
        
        self.stdout.write(self.style.SUCCESS('✅ All data imported successfully!'))

    def clear_existing_data(self):
        """Clear all existing data from the database"""
        self.stdout.write('🧹 Clearing existing data...')
        
        # Delete in reverse order to avoid foreign key issues
        models_to_clear = [
            GalleryImage, Testimonial, SWOT, RiskMitigation, FAQ,
            ProcessStep, FinancialProjection, TeamMember, CompanyProfile,
            Product, ProductCategory, ValueAddition, Statistic,
            HeroSlide, SiteSetting
        ]
        
        for model in models_to_clear:
            try:
                count = model.objects.all().delete()[0]
                if count > 0:
                    self.stdout.write(f'  - Deleted {count} {model.__name__} records')
            except:
                pass
        
        self.stdout.write(self.style.SUCCESS('✅ Data cleared'))

    def create_site_settings(self):
        """Create site settings from the business proposal"""
        self.stdout.write('📝 Creating site settings...')
        
        SiteSetting.objects.create(
            site_name='AJ Poultry Limited',
            site_tagline='The Gold Standard of Poultry Flavor',
            email='ajpoultrys2023@gmail.com',
            phone='+254 703 176 492',
            address='P.O. Box 1915, Kilifi',
            location='Kakuyu village, Weru area, Malindi Constituency, Kilifi County',
            about_text="""
            <p>AJ Poultry Ltd is a dynamic and forward-thinking poultry farming venture founded by three dedicated family members, Selina Sidi Kalume, Farida Karisa Katana and Karisa Kalume Karisa. Situated in the heart of Weru, Malindi Constituency, Kilifi County, Kenya, the company specializes in the production of high-quality layers and broilers, with a mission to contribute to local food security and economic growth.</p>
            <p>With a planned expansion to 300,000 layers and 80,000 broilers over five years, AJ Poultry is committed to embracing modern farming techniques while honoring traditional practices by introducing 10,000 'Kienyeji' poultry.</p>
            <p>At AJ Poultry, we are not just farming; we are cultivating sustainable prosperity for our community and beyond.</p>
            """,
            mission="""
            <p>To adopt commercially oriented, innovative and modern poultry production supply chains.</p>
            """,
            vision="""
            <p>To be a premier poultry farm in Kilifi County and beyond.</p>
            """,
            core_values="""
            <ul>
                <li><strong>Quality:</strong> Commitment to maintaining high-quality standards</li>
                <li><strong>Innovation:</strong> Embracing modern farming techniques</li>
                <li><strong>Sustainability:</strong> Environmental responsibility and sustainable practices</li>
                <li><strong>Community:</strong> Contributing to local food security and economic growth</li>
            </ul>
            """
        )
        self.stdout.write(self.style.SUCCESS('  ✅ Site settings created'))

    def create_hero_slides(self):
        """Create hero slides from the business proposal"""
        self.stdout.write('🎠 Creating hero slides...')
        
        slides_data = [
            {
                'title': 'Welcome to AJ Poultry',
                'subtitle': 'The Gold Standard of Poultry Flavor',
                'description': '<p>Premium poultry products from our farm to your table. We specialize in high-quality layers and broilers production.</p>',
                'button_text': 'Explore Our Products',
                'button_url': '/products/',
                'order': 0,
                'is_active': True
            },
            {
                'title': '50,000+ Layers & Growing',
                'subtitle': 'Planned expansion to 300,000 layers',
                'description': '<p>We produce high-quality eggs with plans to expand significantly over the next five years.</p>',
                'button_text': 'Learn More',
                'button_url': '/about/',
                'order': 1,
                'is_active': True
            },
            {
                'title': '20,000+ Broilers',
                'subtitle': 'Premium quality chicken meat',
                'description': '<p>Using Cobb 500 broilers, we produce the highest quality chicken meat with excellent feed conversion rates.</p>',
                'button_text': 'View Products',
                'button_url': '/products/',
                'order': 2,
                'is_active': True
            }
        ]
        
        for data in slides_data:
            HeroSlide.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Hero slides created'))

    def create_statistics(self):
        """Create statistics from the business proposal"""
        self.stdout.write('📊 Creating statistics...')
        
        stats_data = [
            {
                'label': 'Layers',
                'value': '50,000',
                'suffix': '+',
                'category': 'layers',
                'icon': 'fas fa-egg',
                'description': 'Current layer population with plans to expand to 300,000',
                'order': 0,
                'is_active': True
            },
            {
                'label': 'Broilers',
                'value': '20,000',
                'suffix': '+',
                'category': 'broilers',
                'icon': 'fas fa-drumstick-bite',
                'description': 'Current broiler population with plans to expand to 80,000',
                'order': 1,
                'is_active': True
            },
            {
                'label': 'Acres of Land',
                'value': '13',
                'suffix': '',
                'category': 'general',
                'icon': 'fas fa-map',
                'description': '13 acres of prime agricultural land in Kilifi County',
                'order': 2,
                'is_active': True
            },
            {
                'label': 'Direct Employment',
                'value': '52',
                'suffix': '+',
                'category': 'general',
                'icon': 'fas fa-users',
                'description': 'Direct employment opportunities with 3x multiplier effect',
                'order': 3,
                'is_active': True
            },
            {
                'label': 'Target Layers',
                'value': '300,000',
                'suffix': '+',
                'category': 'layers',
                'icon': 'fas fa-chart-line',
                'description': 'Target layer population within 5 years',
                'order': 4,
                'is_active': True
            },
            {
                'label': 'Target Broilers',
                'value': '80,000',
                'suffix': '+',
                'category': 'broilers',
                'icon': 'fas fa-chart-line',
                'description': 'Target broiler population within 5 years',
                'order': 5,
                'is_active': True
            }
        ]
        
        for data in stats_data:
            Statistic.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Statistics created'))

    def create_value_additions(self):
        """Create value addition items"""
        self.stdout.write('💎 Creating value additions...')
        
        values_data = [
            {
                'title': 'Egg Production',
                'icon': 'fas fa-egg',
                'description': '<p>High-quality eggs from 50,000+ layers with plans to expand to 300,000. Our ISA Brown layers produce up to 500 first-quality eggs with exceptional feed conversion.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'title': 'Broiler Production',
                'icon': 'fas fa-drumstick',
                'description': '<p>20,000+ broilers using Cobb 500 breed, the world\'s most effective broiler with the lowest feed conversion and best growth rate (1.2kg in 32 days).</p>',
                'order': 1,
                'is_active': True
            },
            {
                'title': 'Egg Processing',
                'icon': 'fas fa-flask',
                'description': '<p>40% of eggs processed into egg white and egg yolk for bakeries. Using Micro25 egg breaking machine with 9,000 eggs/hour capacity.</p>',
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Eggshell Flour',
                'icon': 'fas fa-powder',
                'description': '<p>95% calcium carbonate content. Processed into powder for animal feed production, reducing waste and creating additional revenue streams.</p>',
                'order': 3,
                'is_active': True
            },
            {
                'title': 'Mobile Kitchen',
                'icon': 'fas fa-truck',
                'description': '<p>Ready-to-eat chicken products sold through our mobile kitchen at strategic locations including Pirates, Mama Ngina Public Grounds, and Malindi public spaces.</p>',
                'order': 4,
                'is_active': True
            }
        ]
        
        for data in values_data:
            ValueAddition.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Value additions created'))

    def create_product_categories(self):
        """Create product categories"""
        self.stdout.write('📁 Creating product categories...')
        
        categories = [
            {'name': 'Eggs', 'slug': 'eggs', 'icon': 'fa-egg'},
            {'name': 'Broilers', 'slug': 'broilers', 'icon': 'fa-drumstick-bite'},
            {'name': 'Processed Products', 'slug': 'processed', 'icon': 'fa-flask'},
            {'name': 'Value Added', 'slug': 'value-added', 'icon': 'fa-plus-circle'},
        ]
        
        for data in categories:
            ProductCategory.objects.create(
                name=data['name'],
                slug=data['slug'],
                icon=data['icon'],
                is_active=True
            )
        
        self.stdout.write(self.style.SUCCESS('  ✅ Product categories created'))

    def create_products(self):
        """Create products from the business proposal"""
        self.stdout.write('📦 Creating products...')
        
        # Get categories
        try:
            eggs_cat = ProductCategory.objects.get(slug='eggs')
            broilers_cat = ProductCategory.objects.get(slug='broilers')
            processed_cat = ProductCategory.objects.get(slug='processed')
            value_cat = ProductCategory.objects.get(slug='value-added')
        except ProductCategory.DoesNotExist:
            self.stdout.write(self.style.WARNING('  ⚠️ Product categories not found, skipping products'))
            return
        
        products_data = [
            {
                'category': eggs_cat,
                'name': 'Premium Whole Eggs',
                'slug': 'premium-whole-eggs',
                'description': '<p>Grade AA eggs from ISA Brown layers. Cleaned, sorted, and packed in trays. Our eggs are known for their exceptional quality and freshness.</p><ul><li>60% of daily production</li><li>Grade AA quality</li><li>Fresh daily collection</li></ul>',
                'price': 390.00,
                'unit': 'per tray',
                'features': '<p><strong>Key Features:</strong></p><ul><li>Grade AA certification</li><li>Freshly collected daily</li><li>Carefully sorted and graded</li><li>Packed in quality trays</li></ul>',
                'order': 0,
                'is_active': True
            },
            {
                'category': broilers_cat,
                'name': 'Premium Broiler Meat',
                'slug': 'premium-broiler-meat',
                'description': '<p>Fresh, high-quality chicken meat from Cobb 500 broilers. Processed with FSSC 22000 and Halal certification.</p><ul><li>Average weight: 1.2kg in 32 days</li><li>Lowest feed conversion</li><li>Best broiler uniformity</li></ul>',
                'price': 420.00,
                'unit': 'per kg',
                'features': '<p><strong>Key Features:</strong></p><ul><li>FSSC 22000 certified</li><li>Halal certified</li><li>Fresh and frozen options</li><li>Assorted cuts available</li></ul>',
                'order': 1,
                'is_active': True
            },
            {
                'category': processed_cat,
                'name': 'Egg Shell Flour',
                'slug': 'egg-shell-flour',
                'description': '<p>95% calcium carbonate content. Processed from egg shells for animal feed production. Rich in calcium, phosphorus, and magnesium.</p><ul><li>95% calcium carbonate</li><li>Rich in minerals</li><li>Perfect for feed formulation</li></ul>',
                'price': 200.00,
                'unit': 'per kg',
                'features': '<p><strong>Key Features:</strong></p><ul><li>95% calcium carbonate</li><li>Contains phosphorus and magnesium</li><li>Traces of zinc, manganese, iron, copper</li><li>Processed in hygienic conditions</li></ul>',
                'order': 2,
                'is_active': True
            },
            {
                'category': processed_cat,
                'name': 'Processed Egg Products',
                'slug': 'processed-egg-products',
                'description': '<p>40% of our egg production goes into processing. Separated egg white and egg yolk, pasteurized and packed for bakery factories.</p><ul><li>Egg white and yolk separated</li><li>Pasteurized for safety</li><li>Perfect for bakeries</li></ul>',
                'price': 350.00,
                'unit': 'per kg',
                'features': '<p><strong>Key Features:</strong></p><ul><li>High-quality separation</li><li>Pasteurized for food safety</li><li>Ready for industrial use</li><li>Consistent quality</li></ul>',
                'order': 3,
                'is_active': True
            },
            {
                'category': value_cat,
                'name': 'Assorted Chicken Cuttings',
                'slug': 'assorted-chicken-cuttings',
                'description': '<p>Premium cuts including wings, legs, and breasts. Perfect for hotels and restaurants.</p><ul><li>Premium quality cuts</li><li>Ideal for hotels and restaurants</li><li>Fresh and frozen available</li></ul>',
                'price': 500.00,
                'unit': 'per kg',
                'features': '<p><strong>Key Features:</strong></p><ul><li>Assorted premium cuts</li><li>Fresh and frozen options</li><li>Restaurant quality</li><li>Competitive pricing</li></ul>',
                'order': 4,
                'is_active': True
            }
        ]
        
        for data in products_data:
            Product.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Products created'))

    def create_company_profile(self):
        """Create company profile"""
        self.stdout.write('📄 Creating company profile...')
        
        CompanyProfile.objects.create(
            registration_number='PVT-5JUE9MZL',
            incorporation_date=date(2023, 8, 8),
            legal_status="""
            <p>AJ Poultry Ltd is a legally registered and incorporated company under the laws of Kenya, the Companies Act, 2015, on 8th of August 2023 and issued with a Certificate of Registration Number PVT-5JUE9MZL.</p>
            <p>The company is owned and operated by three family members namely Selina Sidi Kalume, Farida Karisa Katana and Karisa Kalume Karisa, who share a common vision for poultry production.</p>
            <p>The legal status ensures compliance with all regulatory requirements, including business licenses and permits, necessary for poultry farming in the Weru area of Malindi Constituency, Kilifi County.</p>
            """,
            shareholding_structure="""
            <table class="table">
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Description</th>
                        <th>Shares Held</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Selina Sidi Kalume</td>
                        <td>Director/Shareholder</td>
                        <td>600</td>
                    </tr>
                    <tr>
                        <td>Farida Karisa Katana</td>
                        <td>Director/Shareholder</td>
                        <td>200</td>
                    </tr>
                    <tr>
                        <td>Karisa Kalume Karisa</td>
                        <td>Director/Shareholder</td>
                        <td>200</td>
                    </tr>
                </tbody>
            </table>
            """,
            directors="""
            <p>The board of directors consists of the three family members who are also the company's founders and major shareholders. Their combined expertise includes business management, politics, finance, and extensive knowledge of poultry farming.</p>
            <ul>
                <li><strong>Selina Sidi Kalume</strong> - Director/Shareholder</li>
                <li><strong>Farida Karisa Katana</strong> - Director/Shareholder</li>
                <li><strong>Karisa Kalume Karisa</strong> - Director/Shareholder</li>
            </ul>
            """,
            business_summary="""
            <p>AJ Poultry Ltd is a dynamic and forward-thinking poultry farming venture founded by three dedicated family members. Situated in the heart of Weru, Malindi Constituency, Kilifi County, Kenya, the company specializes in the production of high-quality layers and broilers, with a mission to contribute to local food security and economic growth.</p>
            <p>With a planned expansion to 300,000 layers and 80,000 broilers over five years, AJ Poultry is committed to embracing modern farming techniques while honoring traditional practices by introducing 10,000 'Kienyeji' poultry.</p>
            <p>At AJ Poultry, we are not just farming; we are cultivating sustainable prosperity for our community and beyond.</p>
            """
        )
        
        self.stdout.write(self.style.SUCCESS('  ✅ Company profile created'))

    def create_team_members(self):
        """Create team members"""
        self.stdout.write('👥 Creating team members...')
        
        team_data = [
            {
                'name': 'Selina Sidi Kalume',
                'position': 'Director/Shareholder',
                'bio': '<p>Founder and Director with extensive experience in business management and poultry farming. Committed to sustainable agricultural practices and community development.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'name': 'Farida Karisa Katana',
                'position': 'Director/Shareholder',
                'bio': '<p>Founder and Director with expertise in finance and operations. Dedicated to ensuring the financial sustainability and operational excellence of AJ Poultry.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'name': 'Karisa Kalume Karisa',
                'position': 'Director/Shareholder',
                'bio': '<p>Founder and Director with deep knowledge of poultry farming and agricultural practices. Passionate about modern farming techniques and quality production.</p>',
                'order': 2,
                'is_active': True
            }
        ]
        
        for data in team_data:
            TeamMember.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Team members created'))

    def create_financial_projections(self):
        """Create financial projections from the business proposal"""
        self.stdout.write('💰 Creating financial projections...')
        
        projections_data = [
            {
                'year': 1,
                'revenue': 259740000.00,
                'gross_profit': 34053492.00,
                'net_earnings': -28334636.00,
                'eggs_production': 342000,
                'broilers_production': 252000,
                'layers_count': 50000
            },
            {
                'year': 2,
                'revenue': 425040000.00,
                'gross_profit': 94243737.00,
                'net_earnings': 34107986.00,
                'eggs_production': 666000,
                'broilers_production': 252000,
                'layers_count': 100000
            },
            {
                'year': 3,
                'revenue': 689040000.00,
                'gross_profit': 154655892.00,
                'net_earnings': 64443772.00,
                'eggs_production': 1296000,
                'broilers_production': 252000,
                'layers_count': 200000
            },
            {
                'year': 4,
                'revenue': 877140000.00,
                'gross_profit': 248876643.00,
                'net_earnings': 128475826.00,
                'eggs_production': 1584000,
                'broilers_production': 252000,
                'layers_count': 250000
            },
            {
                'year': 5,
                'revenue': 985740000.00,
                'gross_profit': 293012598.00,
                'net_earnings': 159054978.00,
                'eggs_production': 1782000,
                'broilers_production': 252000,
                'layers_count': 300000
            }
        ]
        
        for data in projections_data:
            FinancialProjection.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Financial projections created'))

    def create_process_steps(self):
        """Create process steps"""
        self.stdout.write('🔄 Creating process steps...')
        
        steps_data = [
            {
                'title': 'Breeding & Hatching',
                'description': '<p>ISA Brown layers and Cobb 500 broilers sourced from Kenchic Limited. Day-old chicks arrive with comprehensive vaccination and health records.</p><ul><li>ISA Brown for layers (500 eggs per hen)</li><li>Cobb 500 for broilers (1.2kg in 32 days)</li><li>Kienyeji poultry (10,000 birds planned)</li></ul>',
                'icon': 'fas fa-egg',
                'step_number': 1,
                'is_active': True
            },
            {
                'title': 'Brooding & Rearing',
                'description': '<p>Controlled environment with temperature management, proper nutrition, and health monitoring. Layers raised for 5 months before laying begins.</p><ul><li>Temperature controlled brooding</li><li>Home-formulated nutrition</li><li>Daily health monitoring</li><li>Automatic feeding and watering</li></ul>',
                'icon': 'fas fa-baby-chick',
                'step_number': 2,
                'is_active': True
            },
            {
                'title': 'Egg Production',
                'description': '<p>50,000+ layers producing high-quality eggs. Daily collection, sorting, and grading. 60% sold as whole eggs, 40% processed.</p><ul><li>Daily egg collection</li><li>Grading: AA, A, B</li><li>Processing for industrial use</li><li>Eggshell flour production</li></ul>',
                'icon': 'fas fa-egg',
                'step_number': 3,
                'is_active': True
            },
            {
                'title': 'Broiler Production',
                'description': '<p>20,000+ broilers raised in deep litter system. Processed with FSSC 22000 and Halal certification.</p><ul><li>Deep litter system</li><li>Optimal stocking density</li><li>30-day growing cycle</li><li>Quality processing</li></ul>',
                'icon': 'fas fa-drumstick-bite',
                'step_number': 4,
                'is_active': True
            },
            {
                'title': 'Processing & Value Addition',
                'description': '<p>State-of-the-art processing facility with automated equipment. Value addition through cutting, marinating, and ready-to-eat products.</p><ul><li>Automated processing line</li><li>FSSC 22000 certified</li><li>Halal certified</li><li>Value-added products</li></ul>',
                'icon': 'fas fa-industry',
                'step_number': 5,
                'is_active': True
            },
            {
                'title': 'Marketing & Distribution',
                'description': '<p>Multi-channel distribution through supermarkets, hotels, restaurants, and our mobile kitchen. Export opportunities in neighboring countries.</p><ul><li>Supermarket partnerships</li><li>Hotel and restaurant supply</li><li>Mobile kitchen concept</li><li>Export market development</li></ul>',
                'icon': 'fas fa-truck',
                'step_number': 6,
                'is_active': True
            }
        ]
        
        for data in steps_data:
            ProcessStep.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Process steps created'))

    def create_faqs(self):
        """Create FAQs from the business proposal"""
        self.stdout.write('❓ Creating FAQs...')
        
        faqs_data = [
            {
                'question': 'What breeds of poultry do you use?',
                'answer': '<p>We use ISA Brown layers for egg production, known for their exceptional performance with up to 500 first-quality eggs. For meat, we use Cobb 500 broilers, the world\'s most effective broiler with the lowest feed conversion and best growth rate.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'question': 'Where do you source your day-old chicks?',
                'answer': '<p>We source all our day-old chicks from Kenchic Limited, a reputable supplier of quality poultry breeds both locally and internationally.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'question': 'What is your production capacity?',
                'answer': '<p>Currently, we have 50,000 layers and 20,000 broilers. Our planned expansion targets 300,000 layers and 80,000 broilers within five years. We also plan to introduce 10,000 Kienyeji poultry.</p>',
                'order': 2,
                'is_active': True
            },
            {
                'question': 'What certifications do you have?',
                'answer': '<p>We are committed to maintaining the highest standards and are working towards FSSC 22000 certification. Our products are Halal certified by the Muslim Council of Kenya and certified healthy by government veterinarians at each stage.</p>',
                'order': 3,
                'is_active': True
            },
            {
                'question': 'Do you process your own feed?',
                'answer': '<p>Yes, we have our own feed production unit. By formulating and producing our own feeds, we reduce production costs by over 50% while ensuring the highest quality nutrition for our birds.</p>',
                'order': 4,
                'is_active': True
            },
            {
                'question': 'How do you ensure food safety?',
                'answer': '<p>We implement strict food safety measures including Good Manufacturing Practices (GMPs), FSSC 22000 standards, and rigorous quality control at every stage. Our products are traceable from egg to table.</p>',
                'order': 5,
                'is_active': True
            }
        ]
        
        for data in faqs_data:
            FAQ.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ FAQs created'))

    def create_swot_items(self):
        """Create SWOT analysis items"""
        self.stdout.write('📊 Creating SWOT items...')
        
        swot_data = [
            {
                'swot_type': 'strength',
                'description': '<p>Healthy relationships with major industry players including suppliers of poultry feeds, medications, and clients for chickens and eggs.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'swot_type': 'strength',
                'description': '<p>State-of-the-art modern chicken coops, tools, and equipment for efficient commercial production.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'swot_type': 'strength',
                'description': '<p>Family-owned business with shared vision and commitment to sustainable prosperity.</p>',
                'order': 2,
                'is_active': True
            },
            {
                'swot_type': 'weakness',
                'description': '<p>New commercial poultry farm in Kenya, requiring time to attract and build customer base.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'swot_type': 'weakness',
                'description': '<p>Initial brand awareness needed in a competitive market.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'swot_type': 'opportunity',
                'description': '<p>Growing demand for poultry products in the Coast Region and across Kenya, with households and businesses requiring constant supply.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'swot_type': 'opportunity',
                'description': '<p>Potential for market contracts and export opportunities to neighboring countries.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'swot_type': 'opportunity',
                'description': '<p>Value addition opportunities through egg processing, mobile kitchen, and diversified product offerings.</p>',
                'order': 2,
                'is_active': True
            },
            {
                'swot_type': 'threat',
                'description': '<p>Global economic downturn affecting household spending on poultry products.</p>',
                'order': 0,
                'is_active': True
            },
            {
                'swot_type': 'threat',
                'description': '<p>Natural disasters including droughts, epidemics, and extreme weather events.</p>',
                'order': 1,
                'is_active': True
            },
            {
                'swot_type': 'threat',
                'description': '<p>Unfavorable government policies and arrival of local competitors.</p>',
                'order': 2,
                'is_active': True
            }
        ]
        
        for data in swot_data:
            SWOT.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ SWOT items created'))

    def create_risk_mitigations(self):
        """Create risk mitigation items"""
        self.stdout.write('🛡️ Creating risk mitigations...')
        
        risks_data = [
            {
                'risk_category': 'Market Risks',
                'risk_description': 'Market fluctuations, demand changes, and price volatility',
                'likelihood': 'High',
                'severity': 'Medium',
                'overall_risk_level': 'Medium',
                'mitigation_measures': '<ul><li>Thorough market research to understand demand trends</li><li>Product diversification across multiple segments</li><li>Consistent market supply and projection planning</li><li>Multiple species and products to reduce concentration risk</li></ul>',
                'order': 0,
                'is_active': True
            },
            {
                'risk_category': 'Disease Management',
                'risk_description': 'Poultry diseases, infections, and health issues',
                'likelihood': 'Medium',
                'severity': 'High',
                'overall_risk_level': 'High',
                'mitigation_measures': '<ul><li>Strict biosecurity measures including controlled access and sanitation</li><li>Comprehensive vaccination schedule with professional veterinarian</li><li>Regular health monitoring and early detection</li><li>Contingency and disaster plans for disease outbreaks</li></ul>',
                'order': 1,
                'is_active': True
            },
            {
                'risk_category': 'Feed Costs',
                'risk_description': 'Feed price fluctuations and supply disruptions',
                'likelihood': 'Medium',
                'severity': 'High',
                'overall_risk_level': 'High',
                'mitigation_measures': '<ul><li>In-house feed formulation and production</li><li>Long-term contracts with suppliers</li><li>Monitoring and improving feed conversion ratios</li><li>Local sourcing of feed ingredients</li></ul>',
                'order': 2,
                'is_active': True
            },
            {
                'risk_category': 'Environmental Risks',
                'risk_description': 'Extreme weather, climate change, environmental factors',
                'likelihood': 'Medium',
                'severity': 'High',
                'overall_risk_level': 'Medium',
                'mitigation_measures': '<ul><li>Climate control systems in poultry houses</li><li>Contingency plans for extreme weather events</li><li>Biogas production from poultry waste</li><li>Water conservation and harvesting systems</li></ul>',
                'order': 3,
                'is_active': True
            },
            {
                'risk_category': 'Financial Risks',
                'risk_description': 'Cash flow issues, cost overruns, financial instability',
                'likelihood': 'High',
                'severity': 'High',
                'overall_risk_level': 'High',
                'mitigation_measures': '<ul><li>Detailed financial projections and budgeting</li><li>Hedging strategies for input costs</li><li>Emergency fund for unforeseen expenses</li><li>Comprehensive insurance coverage</li></ul>',
                'order': 4,
                'is_active': True
            },
            {
                'risk_category': 'Labor and Management',
                'risk_description': 'Staff turnover, skill gaps, management issues',
                'likelihood': 'Medium',
                'severity': 'High',
                'overall_risk_level': 'High',
                'mitigation_measures': '<ul><li>Regular staff training and development</li><li>Succession planning for key positions</li><li>Competitive compensation packages</li><li>Performance monitoring systems</li></ul>',
                'order': 5,
                'is_active': True
            }
        ]
        
        for data in risks_data:
            RiskMitigation.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Risk mitigations created'))

    def create_testimonials(self):
        """Create testimonials"""
        self.stdout.write('⭐ Creating testimonials...')
        
        testimonials_data = [
            {
                'name': 'John Mwangi',
                'position': 'Restaurant Owner',
                'company': 'Coastal Delights Restaurant',
                'content': '<p>"AJ Poultry provides the highest quality eggs and poultry products in the region. Their commitment to quality and timely delivery has made them our preferred supplier. The consistency and freshness of their products is unmatched."</p>',
                'rating': 5,
                'order': 0,
                'is_active': True
            },
            {
                'name': 'Mary Wanjiru',
                'position': 'Head Chef',
                'company': 'Four Star Hotel - Mombasa',
                'content': '<p>"We have been sourcing our chicken from AJ Poultry for six months now. The quality of their broiler meat is exceptional - always fresh, well-processed, and consistent in quality. Their professional approach to poultry farming is commendable."</p>',
                'rating': 5,
                'order': 1,
                'is_active': True
            },
            {
                'name': 'David Otieno',
                'position': 'Purchasing Manager',
                'company': 'Naivas Supermarkets',
                'content': '<p>"AJ Poultry has become a reliable supplier for our supermarket chain. Their eggs are always fresh, well-graded, and competitively priced. The growing demand from our customers is testament to their quality products."</p>',
                'rating': 4,
                'order': 2,
                'is_active': True
            }
        ]
        
        for data in testimonials_data:
            Testimonial.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Testimonials created'))

    def create_gallery_images(self):
        """Create gallery placeholders"""
        self.stdout.write('🖼️ Creating gallery images...')
        
        gallery_data = [
            {
                'title': 'Modern Poultry Houses',
                'category': 'Facilities',
                'description': 'State-of-the-art poultry houses with automated systems',
                'order': 0,
                'is_active': True
            },
            {
                'title': 'ISA Brown Layers',
                'category': 'Layers',
                'description': 'Our premium ISA Brown layers producing high-quality eggs',
                'order': 1,
                'is_active': True
            },
            {
                'title': 'Cobb 500 Broilers',
                'category': 'Broilers',
                'description': 'World-class Cobb 500 broilers raised for premium meat',
                'order': 2,
                'is_active': True
            },
            {
                'title': 'Egg Grading Facility',
                'category': 'Processing',
                'description': 'Automated egg grading and sorting equipment',
                'order': 3,
                'is_active': True
            },
            {
                'title': 'Processing Unit',
                'category': 'Processing',
                'description': 'FSSC 22000 certified processing facility',
                'order': 4,
                'is_active': True
            },
            {
                'title': 'Feed Production',
                'category': 'Facilities',
                'description': 'On-site feed production unit',
                'order': 5,
                'is_active': True
            }
        ]
        
        for data in gallery_data:
            GalleryImage.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Gallery images created'))

    def create_impact_metrics(self):
        """Create impact metrics for the financial section"""
        self.stdout.write('📊 Creating impact metrics...')
        
        metrics_data = [
            {
                'metric_type': 'employment',
                'title': 'Direct Employment Created',
                'description': '<p>AJ Poultry has created stable employment opportunities for the local community. With 52+ direct jobs and a 3x multiplier effect, we are transforming lives in Kilifi County.</p><ul><li>52+ permanent positions</li><li>3x indirect employment multiplier</li><li>Focus on youth and women</li><li>Skill development programs</li></ul>',
                'current_value': '52+',
                'target_value': '150+',
                'icon': 'fas fa-users',
                'color': '#2d5a3d',
                'percentage': 35,
                'order': 0
            },
            {
                'metric_type': 'economic',
                'title': 'Local Economy Boost',
                'description': '<p>Through local sourcing, partnerships, and community engagement, AJ Poultry is stimulating economic growth in the Weru area and beyond.</p><ul><li>Ksh 405M+ total investment</li><li>Local supplier partnerships</li><li>Market linkages created</li><li>Infrastructure development</li></ul>',
                'current_value': 'Ksh 405M+',
                'target_value': 'Ksh 1B+',
                'icon': 'fas fa-coins',
                'color': '#d4a747',
                'percentage': 40,
                'order': 1
            },
            {
                'metric_type': 'social',
                'title': 'Food Security Enhanced',
                'description': '<p>AJ Poultry is contributing to national food security by producing high-quality poultry products locally, reducing reliance on imports.</p><ul><li>50,000+ layers currently</li><li>300,000+ layers target</li><li>20,000+ broilers</li><li>10,000 Kienyeji poultry</li></ul>',
                'current_value': '70,000+ birds',
                'target_value': '390,000+ birds',
                'icon': 'fas fa-egg',
                'color': '#e74c3c',
                'percentage': 18,
                'order': 2
            },
            {
                'metric_type': 'social',
                'title': 'Women & Youth Empowerment',
                'description': '<p>AJ Poultry is committed to empowering women and youth through employment, training, and supplier diversity programs.</p><ul><li>Equal employment opportunities</li><li>Women-owned supplier diversity</li><li>Youth mentorship programs</li><li>Capacity building initiatives</li></ul>',
                'current_value': '40% women employed',
                'target_value': '60% women employed',
                'icon': 'fas fa-female',
                'color': '#9b59b6',
                'percentage': 67,
                'order': 3
            },
            {
                'metric_type': 'environmental',
                'title': 'Sustainable Farming',
                'description': '<p>AJ Poultry is committed to environmental sustainability through waste management, renewable energy, and conservation practices.</p><ul><li>Biogas from poultry waste</li><li>Solar energy integration</li><li>Water conservation</li><li>Zero pollution policy</li></ul>',
                'current_value': 'Carbon Neutral',
                'target_value': 'Net Positive',
                'icon': 'fas fa-leaf',
                'color': '#27ae60',
                'percentage': 25,
                'order': 4
            },
            {
                'metric_type': 'community',
                'title': 'Community Development',
                'description': '<p>AJ Poultry is actively involved in community development through various outreach programs and partnerships.</p><ul><li>Local infrastructure support</li><li>Education and training</li><li>Health awareness programs</li><li>Community partnerships</li></ul>',
                'current_value': '10+ programs',
                'target_value': '50+ programs',
                'icon': 'fas fa-hand-holding-heart',
                'color': '#f39c12',
                'percentage': 20,
                'order': 5
            }
        ]
        
        for data in metrics_data:
            ImpactMetric.objects.create(**data)
        
        self.stdout.write(self.style.SUCCESS('  ✅ Impact metrics created'))

def create_community_impacts(self):
    """Create community impact stories"""
    self.stdout.write('🏘️ Creating community impact stories...')
    
    stories_data = [
        {
            'title': 'Employment Transformation in Weru',
            'description': '<p>AJ Poultry has transformed the local employment landscape by providing 52+ stable jobs to community members. Employees receive competitive salaries, health benefits, and ongoing training opportunities.</p><p><strong>Impact:</strong></p><ul><li>52+ families now have stable income</li><li>3x indirect employment created</li><li>Skills development programs</li><li>Career advancement opportunities</li></ul>',
            'impact_category': 'employment',
            'beneficiary_count': '52+ families',
            'location': 'Weru, Malindi',
            'is_featured': True,
            'order': 0
        },
        {
            'title': 'Women in Poultry Farming',
            'description': '<p>AJ Poultry is leading the way in women\'s empowerment in agriculture. With women holding key leadership positions and comprising 40% of the workforce, we are breaking barriers in the poultry industry.</p><p><strong>Impact:</strong></p><ul><li>Women in leadership positions</li><li>Female-owned supplier programs</li><li>Mentorship initiatives</li><li>Work-life balance support</li></ul>',
            'impact_category': 'women_empowerment',
            'beneficiary_count': '40% of workforce',
            'location': 'Kilifi County',
            'is_featured': True,
            'order': 1
        },
        {
            'title': 'Youth Employment Initiative',
            'description': '<p>Through targeted youth employment programs, AJ Poultry is providing opportunities for young people in the community. Youth are being trained in modern poultry farming techniques and agricultural business.</p><p><strong>Impact:</strong></p><ul><li>Youth internships available</li><li>Training programs</li><li>Entrepreneurship support</li><li>Career guidance</li></ul>',
            'impact_category': 'youth',
            'beneficiary_count': '30+ youth trained',
            'location': 'Kilifi County',
            'is_featured': False,
            'order': 2
        },
        {
            'title': 'Local Economic Growth',
            'description': '<p>AJ Poultry\'s operations have stimulated significant economic growth in the local area. Through local procurement, partnerships, and infrastructure development, the business has become a cornerstone of the local economy.</p><p><strong>Impact:</strong></p><ul><li>Ksh 405M+ investment</li><li>Local supplier partnerships</li><li>Infrastructure improvements</li><li>Market development</li></ul>',
            'impact_category': 'economy',
            'beneficiary_count': '100+ businesses',
            'location': 'Weru & Surrounding Areas',
            'is_featured': False,
            'order': 3
        },
        {
            'title': 'Food Security Program',
            'description': '<p>By producing high-quality poultry products locally, AJ Poultry is contributing to food security in the region. The farm provides a reliable supply of eggs and chicken meat to local markets and institutions.</p><p><strong>Impact:</strong></p><ul><li>50,000+ layers producing eggs</li><li>20,000+ broilers for meat</li><li>Local market supply</li><li>Reduced import reliance</li></ul>',
            'impact_category': 'health',
            'beneficiary_count': '100,000+ consumers',
            'location': 'Kilifi County',
            'is_featured': False,
            'order': 4
        }
    ]
    
    for data in stories_data:
        CommunityImpact.objects.create(**data)
    
    self.stdout.write(self.style.SUCCESS('  ✅ Community impact stories created'))