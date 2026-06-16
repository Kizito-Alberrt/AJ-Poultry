#!/bin/bash

# AJ POULTRY LIMITED - COMPLETE BUSINESS PROCESS SIMULATION
# Based on the Business Proposal October 2023
# Author: AJ Poultry Management Team

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m' # No Color

# Company Information
COMPANY_NAME="AJ Poultry Limited"
COMPANY_TAGLINE="The Gold Standard of Poultry Flavor"
LOCATION="Kakuyu village, Weru area, Malindi Constituency, Kilifi County"
REGISTRATION="PVT-5JUE9MZL"
INCORPORATION="August 8, 2023"

# Production Targets (from the profile)
TARGET_LAYERS=300000
TARGET_BROILERS=80000
INITIAL_LAYERS=50000
INITIAL_BROILERS=20000
LAND_ACRES=13

# Financials (from the profile)
TOTAL_CAPITAL=405291821
EQUITY_INVESTED=135628406
LOAN_REQUESTED=200000000
WORKING_CAPITAL=44029216

# Product Prices (from the profile)
EGG_PRICE_PER_TRAY=390
BROILER_PRICE_PER_KG=420
SPENT_LAYER_PRICE=450

# ============================================
# UTILITY FUNCTIONS
# ============================================

print_header() {
    echo ""
    echo -e "${PURPLE}╔══════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${PURPLE}║${NC} ${WHITE}$1${NC}"
    echo -e "${PURPLE}╚══════════════════════════════════════════════════════════════╝${NC}"
    echo ""
}

print_section() {
    echo ""
    echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${CYAN}▶ $1${NC}"
    echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_value() {
    echo -e "${WHITE}$1${NC}: ${GREEN}$2${NC}"
}

print_highlight() {
    echo -e "${YELLOW}$1${NC}"
}

progress_bar() {
    local duration=$1
    local steps=20
    echo -n "["
    for ((i=0; i<steps; i++)); do
        sleep $(echo "scale=2; $duration/$steps" | bc)
        echo -n "#"
    done
    echo "]"
    echo ""
}

# ============================================
# COMPANY INTRODUCTION
# ============================================

introduction() {
    clear
    print_header "AJ POULTRY LIMITED - BUSINESS PROCESS SIMULATION"
    
    echo -e "${WHITE}${COMPANY_TAGLINE}${NC}"
    echo ""
    echo -e "${BLUE}Company Profile:${NC}"
    echo -e "  • Location: ${WHITE}${LOCATION}${NC}"
    echo -e "  • Registration: ${WHITE}${REGISTRATION}${NC}"
    echo -e "  • Incorporation: ${WHITE}${INCORPORATION}${NC}"
    echo -e "  • Land: ${WHITE}${LAND_ACRES} acres${NC}"
    echo -e "  • Mission: ${WHITE}To adopt commercially oriented, innovative and modern poultry production supply chains${NC}"
    echo -e "  • Vision: ${WHITE}To be a premier poultry farm in Kilifi County and beyond${NC}"
    echo ""
    echo -e "${BLUE}Ownership Structure:${NC}"
    echo -e "  • Selina Sidi Kalume - Director/Shareholder (600 shares)"
    echo -e "  • Farida Karisa Katana - Director/Shareholder (200 shares)"
    echo -e "  • Karisa Kalume Karisa - Director/Shareholder (200 shares)"
    echo ""
    
    read -p "Press Enter to start the business process simulation..."
}

# ============================================
# PHASE 1: BUSINESS SETUP & INFRASTRUCTURE
# ============================================

phase_setup() {
    print_header "PHASE 1: BUSINESS SETUP & INFRASTRUCTURE DEVELOPMENT"
    
    print_info "Setting up the poultry farm infrastructure..."
    echo ""
    
    # Land Development
    print_section "Land Development"
    echo -e "• Total Land: ${WHITE}13 Acres${NC}"
    echo -e "• Location: ${WHITE}${LOCATION}${NC}"
    echo -e "• Land Value: ${WHITE}Ksh 56,000,000${NC}"
    echo ""
    
    # Buildings
    print_section "Buildings & Infrastructure"
    
    echo -e "${BLUE}Poultry Houses:${NC}"
    echo -e "  • 7 Brooding houses (under construction - 70% complete)"
    echo -e "  • Layer houses for 50,000 birds (Phase 1)"
    echo -e "  • Broiler houses for 20,000 birds"
    echo -e "  • Feed storage facilities"
    echo -e "  • Processing units"
    echo ""
    
    echo -e "${BLUE}Facilities:${NC}"
    echo -e "  • Egg sorting, grading and packaging site"
    echo -e "  • Egg breaker/separator/pasteurizer plant"
    echo -e "  • Broiler slaughter house"
    echo -e "  • Cold rooms (40ft container)"
    echo -e "  • Waste management systems"
    echo -e "  • Water reservoir with 10 tanks (10,000L each)"
    echo -e "  • Staff accommodation"
    echo -e "  • Veterinary clinic"
    echo ""
    
    # Equipment
    print_section "Equipment & Machinery"
    
    echo -e "${BLUE}From China (Maxxy Trading Company Ltd):${NC}"
    echo -e "  • 13 Battery Cages (PVC coated electro-galvanized wire)"
    echo -e "  • TZ-5400 Automatic Egg Grading Machine"
    echo -e "  • Automatic feeding and drinking systems"
    echo -e "  • Egg collection systems"
    echo -e "  • LED light detection devices"
    echo -e "  • PLC electronic grading system"
    echo ""
    
    echo -e "${BLUE}Processing Equipment:${NC}"
    echo -e "  • Slaughtering equipment"
    echo -e "  • Scalding equipment"
    echo -e "  • De-feathering equipment"
    echo -e "  • Evisceration equipment"
    echo -e "  • Chilling equipment"
    echo -e "  • Packaging and labeling equipment"
    echo -e "  • Micro25 Egg Breaking Machine (9000 eggs/hour)"
    echo ""
    
    echo -e "${BLUE}Vehicles:${NC}"
    echo -e "  • 5 Trucks (3MT) - 2 for broilers, 3 for eggs"
    echo -e "  • 1 Mobile Kitchen truck"
    echo ""
    
    print_success "Infrastructure setup in progress (70% complete)"
    
    # Investment Summary
    print_section "Investment Summary"
    print_value "Total Capital Required" "Ksh $(printf "%'d" $TOTAL_CAPITAL)"
    print_value "Equity Invested" "Ksh $(printf "%'d" $EQUITY_INVESTED)"
    print_value "Loan Required" "Ksh $(printf "%'d" $LOAN_REQUESTED)"
    print_value "Working Capital" "Ksh $(printf "%'d" $WORKING_CAPITAL)"
    echo ""
    
    read -p "Press Enter to continue to Phase 2..."
}

# ============================================
# PHASE 2: BREED SELECTION & STOCK PROCUREMENT
# ============================================

phase_breeding() {
    print_header "PHASE 2: BREED SELECTION & STOCK PROCUREMENT"
    
    print_info "Selecting and procuring high-quality poultry breeds..."
    echo ""
    
    # Layer Breed
    print_section "Layer Breed: ISA Brown"
    
    echo -e "${WHITE}Origin:${NC} France"
    echo -e "${WHITE}Supplier:${NC} Kenchic Limited"
    echo ""
    echo -e "${BLUE}Characteristics:${NC}"
    echo -e "  • 40+ years of excellent performance"
    echo -e "  • Best brown laying hen in the world"
    echo -e "  • Exceptional feed conversion"
    echo -e "  • Capable of laying up to 500 first quality eggs"
    echo -e "  • Adapts well to different climates"
    echo -e "  • Excellent persistency in egg production"
    echo ""
    echo -e "${BLUE}Production Schedule:${NC}"
    echo -e "  • Brooding period: 5 months"
    echo -e "  • Laying period: 18 months"
    echo -e "  • Initial flock: ${WHITE}50,000 birds${NC}"
    echo -e "  • Target flock: ${WHITE}300,000 birds (by Year 5)${NC}"
    echo ""
    
    # Broiler Breed
    print_section "Broiler Breed: Cobb 500"
    
    echo -e "${WHITE}Origin:${NC} Global (Cobb-Vantress)"
    echo -e "${WHITE}Supplier:${NC} Kenchic Limited"
    echo ""
    echo -e "${BLUE}Characteristics:${NC}"
    echo -e "  • World's most effective broiler"
    echo -e "  • Lowest feed conversion"
    echo -e "  • Best growth rate"
    echo -e "  • Average weight gain: 1.2kg in 32 days"
    echo -e "  • Thrives on low-cost nutrition"
    echo -e "  • Best broiler uniformity for processing"
    echo ""
    echo -e "${BLUE}Production Schedule:${NC}"
    echo -e "  • Rearing period: 30 days"
    echo -e "  • Initial flock: ${WHITE}20,000 birds${NC}"
    echo -e "  • Target flock: ${WHITE}80,000 birds (by Year 5)${NC}"
    echo ""
    
    # Traditional Breed
    print_section "Kienyeji Poultry"
    
    echo -e "${BLUE}Plan:${NC}"
    echo -e "  • 10,000 'Kienyeji' poultry planned"
    echo -e "  • Honoring traditional practices"
    echo -e "  • Meeting local market preferences"
    echo ""
    
    print_success "Breed selection completed with Kenchic Limited"
    
    read -p "Press Enter to continue to Phase 3..."
}

# ============================================
# PHASE 3: FEED & NUTRITION MANAGEMENT
# ============================================

phase_feeds() {
    print_header "PHASE 3: FEED & NUTRITION MANAGEMENT"
    
    print_info "Managing poultry nutrition and feed production..."
    echo ""
    
    # Feed Strategy
    print_section "Feed Strategy"
    
    echo -e "${BLUE}Approach:${NC} On-farm feed formulation and production"
    echo -e "${BLUE}Benefit:${NC} Reduce production costs by over 50%"
    echo ""
    
    # Layers Feed
    print_section "Layers Feeding Schedule"
    
    echo -e "${WHITE}Age${NC} | ${WHITE}Feed Type${NC} | ${WHITE}Quantity${NC} | ${WHITE}Price/70kg${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "1-60 days   | Chick mash   | 2kg/bird     | Ksh 4,000"
    echo -e "61-75 days  | Grower mash  | 7kg/bird     | Ksh 4,000"
    echo -e "76+ days    | Layers mash  | 140g/day     | Ksh 4,000"
    echo ""
    
    # Broilers Feed
    print_section "Broilers Feeding Schedule"
    
    echo -e "${WHITE}Age${NC} | ${WHITE}Feed Type${NC} | ${WHITE}Quantity${NC} | ${WHITE}Price/50kg${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "0-3 weeks   | Starter mash | 0.85kg/day  | Ksh 4,180"
    echo -e "4-5 weeks   | Finisher mash | 2.1kg/day  | Ksh 3,850"
    echo ""
    
    # Feed Ingredients
    print_section "Feed Sources"
    
    echo -e "${BLUE}Primary Ingredients:${NC}"
    echo -e "  • Maize (cultivated on-site)"
    echo -e "  • Soybeans (cultivated on-site)"
    echo -e "  • Sorghum (cultivated on-site)"
    echo -e "  • Additional sourced from:"
    echo -e "    - Local farmers"
    echo -e "    - Tanzania"
    echo -e "    - Uganda"
    echo ""
    
    # Feed Mill
    print_section "Feed Mill Equipment"
    
    echo -e "${BLUE}Feed Processing Machinery:${NC}"
    echo -e "  • Grinding equipment"
    echo -e "  • Mixing equipment"
    echo -e "  • Pelleting equipment"
    echo -e "  • Storage facilities"
    echo ""
    
    # Water Provision
    print_section "Water Provision"
    
    echo -e "${BLUE}Water Sources:${NC}"
    echo -e "  • 2 Boreholes (4 cubic meters each)"
    echo -e "  • 10 Water tanks (10,000L each)"
    echo ""
    
    echo -e "${BLUE}Water Consumption Rates:${NC}"
    echo -e "Layers (per 1000 birds):"
    echo -e "  • 4 weeks: 100 L | 12 weeks: 160 L"
    echo -e "  • 18 weeks: 200 L | 50% Production: 220 L"
    echo -e "  • 90% Production: 270 L"
    echo ""
    echo -e "Broilers (per 1000 birds):"
    echo -e "  • Week 1: 65 L | Week 2: 120 L | Week 3: 180 L"
    echo -e "  • Week 4: 245 L | Week 5: 290 L | Week 6: 330 L"
    echo -e "  • Week 7: 335 L | Week 8: 370 L"
    echo ""
    
    print_success "Feed management system established"
    
    read -p "Press Enter to continue to Phase 4..."
}

# ============================================
# PHASE 4: HEALTH & VACCINATION PROGRAM
# ============================================

phase_health() {
    print_header "PHASE 4: HEALTH & VACCINATION PROGRAM"
    
    print_info "Implementing comprehensive health management..."
    echo ""
    
    # Layers Vaccination
    print_section "Layers Vaccination Schedule (per 1000 birds)"
    
    echo -e "${WHITE}Day${NC} | ${WHITE}Vaccine${NC} | ${WHITE}Method${NC} | ${WHITE}Cost (Ksh)${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "1      | Liquid paraffin  | Drink    | 250"
    echo -e "1-3    | Mild antibiotic  | Drink    | 400"
    echo -e "1-14   | Vitamins         | Drink    | 1,050"
    echo -e "7      | Newcastle + IB   | Drink    | 800"
    echo -e "14     | Gumboro-intermediate | Drink | 900"
    echo -e "21     | Newcastle + IB   | Drink    | 800"
    echo -e "28     | Gumboro-intermediate+ | Drink | 900"
    echo -e "35     | Newcastle + IB   | Drink    | 800"
    echo -e "6-8    | Fowl typhoid     | Injection | 4,000"
    echo -e "8      | Fowl pox         | Injection | 800"
    echo -e "12     | Fowl typhoid     | Injection | 4,000"
    echo -e "14     | Deworming        | Drink    | 1,800"
    echo -e "16     | 7k vaccine       | Injection | 18,500"
    echo ""
    echo -e "${WHITE}Total Vaccination Cost: Ksh 35,000${NC}"
    echo ""
    
    # Broilers Vaccination
    print_section "Broilers Vaccination Schedule (per 1000 birds)"
    
    echo -e "${WHITE}Day${NC} | ${WHITE}Vaccine${NC} | ${WHITE}Method${NC} | ${WHITE}Cost (Ksh)${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "7      | Newcastle        | Drink    | 800"
    echo -e "14     | Gumboro Intermediate | Drink | 900"
    echo -e "21     | Newcastle        | Drink    | 800"
    echo ""
    echo -e "${WHITE}Total Vaccination Cost: Ksh 2,500${NC}"
    echo ""
    
    # Health Management
    print_section "Health Management Protocols"
    
    echo -e "${BLUE}Biosecurity Measures:${NC}"
    echo -e "  • Foot baths at each house entrance"
    echo -e "  • Automated feeding and watering"
    echo -e "  • Automated egg collection"
    echo -e "  • Professional veterinary team"
    echo -e "  • Daily scouting for early detection"
    echo -e "  • 100m separation between broiler and layer units"
    echo -e "  • 50ft spacing between poultry houses"
    echo ""
    
    echo -e "${BLUE}Certifications:${NC}"
    echo -e "  • FSSC 22000 (Food Safety System Certification)"
    echo -e "  • Halal Certification (Muslim Council of Kenya)"
    echo -e "  • Government veterinary certification"
    echo -e "  • NEMA Compliance"
    echo -e "  • KEBS Standards"
    echo -e "  • OHS Compliance"
    echo ""
    
    print_success "Health management program implemented"
    
    read -p "Press Enter to continue to Phase 5..."
}

# ============================================
# PHASE 5: PRODUCTION & PROCESSING
# ============================================

phase_production() {
    print_header "PHASE 5: PRODUCTION & PROCESSING OPERATIONS"
    
    print_info "Executing daily production and value addition..."
    echo ""
    
    # Production Schedule
    print_section "Production Schedule"
    
    echo -e "${BLUE}Layers Production:${NC}"
    echo -e "  • Initial flock: ${WHITE}50,000 birds${NC}"
    echo -e "  • Daily egg production: ~45,000 eggs (90% production rate)"
    echo -e "  • Egg collection: Manual, daily"
    echo -e "  • Egg grading: 5-7 levels (Grade AA, A, B)"
    echo -e "  • Processing: 60% whole eggs, 40% processed eggs"
    echo ""
    
    echo -e "${BLUE}Broilers Production:${NC}"
    echo -e "  • Initial flock: ${WHITE}20,000 birds${NC}"
    echo -e "  • Rearing period: 30 days"
    echo -e "  • Average weight: 1.2kg at 32 days"
    echo -e "  • Total production: 25,200 kg per cycle"
    echo ""
    
    # Value Addition
    print_section "Value Addition Process"
    
    echo -e "${BLUE}1. Egg Processing:${NC}"
    echo -e "   a) Collection → Cleaning → Candling → Grading → Packing"
    echo -e "   b) Egg breaking (Micro25: 9,000 eggs/hour)"
    echo -e "   c) Separation: Egg white & egg yolk"
    echo -e "   d) Pasteurization and packaging"
    echo -e "   e) Eggshell processing into flour"
    echo ""
    
    echo -e "${BLUE}2. Broiler Processing:${NC}"
    echo -e "   a) Pre-processing (8-12 hours feed withdrawal)"
    echo -e "   b) Primary processing:"
    echo -e "      • Stunning (electrical)"
    echo -e "      • Slaughtering"
    echo -e "      • Scalding (hot water)"
    echo -e "      • De-feathering"
    echo -e "      • Evisceration"
    echo -e "      • Washing"
    echo -e "      • Chilling"
    echo -e "   c) Secondary processing:"
    echo -e "      • Cutting (wings, legs, breast)"
    echo -e "      • Deboning"
    echo -e "      • Portioning"
    echo -e "   d) Further processing:"
    echo -e "      • Marinating"
    echo -e "      • Sausages"
    echo -e "      • Broths"
    echo -e "      • Pet food"
    echo -e "      • Ready-to-eat products"
    echo ""
    
    print_success "Production and processing systems operational"
    
    read -p "Press Enter to continue to Phase 6..."
}

# ============================================
# PHASE 6: MARKETING & SALES
# ============================================

phase_marketing() {
    print_header "PHASE 6: MARKETING & SALES STRATEGY"
    
    print_info "Implementing multi-channel sales and marketing..."
    echo ""
    
    # Products
    print_section "Product Portfolio"
    
    echo -e "${BLUE}1. Whole Eggs${NC}"
    echo -e "   • 60% of daily production"
    echo -e "   • Cleaned, sorted, packed in trays"
    echo -e "   • Price: ${WHITE}Ksh 390 per tray${NC}"
    echo -e "   • Target: Local markets, supermarkets, retailers"
    echo ""
    
    echo -e "${BLUE}2. Processed Eggs${NC}"
    echo -e "   • 40% of daily production"
    echo -e "   • Egg white, egg yolk, pasteurized"
    echo -e "   • Target: Bakery factories (Fayaz Ltd, United Millers)"
    echo ""
    
    echo -e "${BLUE}3. Eggshell Flour${NC}"
    echo -e "   • 95% calcium carbonate"
    echo -e "   • Target: Animal feed processors"
    echo ""
    
    echo -e "${BLUE}4. Broiler Meat${NC}"
    echo -e "   • Fresh and frozen cuts"
    echo -e "   • Price: ${WHITE}Ksh 420 per kg${NC}"
    echo -e "   • Target: Hotels, restaurants, supermarkets"
    echo ""
    
    # Sales Channels
    print_section "Sales Channels"
    
    echo -e "${BLUE}1. Direct Sales:${NC}"
    echo -e "   • Farmers' markets"
    echo -e "   • Grocery stores"
    echo -e "   • Roadside stalls"
    echo ""
    
    echo -e "${BLUE}2. Wholesale Distribution:${NC}"
    echo -e "   • Carrefour"
    echo -e "   • Naivas"
    echo -e "   • Quickmat"
    echo ""
    
    echo -e "${BLUE}3. Institutional Sales:${NC}"
    echo -e "   • AJ 4 Star Hotel (Syokimau, Nairobi)"
    echo -e "   • Hotels and restaurants (Coast region)"
    echo ""
    
    echo -e "${BLUE}4. Mobile Kitchen:${NC}"
    echo -e "   • Pirates (Mombasa)"
    echo -e "   • Mama Ngina Public Grounds"
    echo -e "   • Malindi public spaces"
    echo "   • Ready-to-eat chicken products"
    echo ""
    
    echo -e "${BLUE}5. Export (Future):${NC}"
    echo -e "   • Neighboring countries"
    echo -e "   • Premium products"
    echo ""
    
    # Annual Sales Projections
    print_section "Annual Sales Projections (Years 1-5)"
    
    echo -e "${WHITE}Year${NC} | ${WHITE}Broilers (kg)${NC} | ${WHITE}Eggs (trays)${NC} | ${WHITE}Spent Layers${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "1      | 252,000         | 342,000        | 0"
    echo -e "2      | 252,000         | 666,000        | 50,000"
    echo -e "3      | 252,000         | 1,296,000      | 0"
    echo -e "4      | 252,000         | 1,584,000      | 150,000"
    echo -e "5      | 252,000         | 1,782,000      | 200,000"
    echo ""
    
    print_success "Marketing and sales strategy implemented"
    
    read -p "Press Enter to continue to Phase 7..."
}

# ============================================
# PHASE 7: FINANCIAL ANALYSIS
# ============================================

phase_financial() {
    print_header "PHASE 7: FINANCIAL ANALYSIS & PROJECTIONS"
    
    print_info "Analyzing financial performance and growth..."
    echo ""
    
    # Revenue Projections
    print_section "Revenue Projections (Years 1-5)"
    
    echo -e "${WHITE}Year${NC} | ${WHITE}Revenue${NC} | ${WHITE}Gross Profit${NC} | ${WHITE}Net Earnings${NC}"
    echo -e "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "1      | Ksh 259,740,000  | Ksh 34,053,492   | Ksh -28,334,636"
    echo -e "2      | Ksh 425,040,000  | Ksh 94,243,737   | Ksh 34,107,986"
    echo -e "3      | Ksh 689,040,000  | Ksh 154,655,892  | Ksh 64,443,772"
    echo -e "4      | Ksh 877,140,000  | Ksh 248,876,643  | Ksh 128,475,826"
    echo -e "5      | Ksh 985,740,000  | Ksh 293,012,598  | Ksh 159,054,978"
    echo ""
    
    # Profitability Analysis
    print_section "Profitability Analysis"
    
    echo -e "${BLUE}Gross Margin Analysis - 20,000 Broilers:${NC}"
    echo ""
    echo -e "${WHITE}Revenue:${NC}"
    echo -e "  • Broiler Sales (25,200 kg @ Ksh 420/kg): ${GREEN}Ksh 10,584,000${NC}"
    echo ""
    
    echo -e "${WHITE}Variable Costs:${NC}"
    echo -e "  • Day Old Chicks (21,000 @ Ksh 135): Ksh 2,835,000"
    echo -e "  • Feeds: Ksh 5,336,175"
    echo -e "  • Disease Control: Ksh 365,000"
    echo -e "  • Brooding: Ksh 60,000"
    echo -e "  • Labor: Ksh 84,000"
    echo -e "  • Transport: Ksh 142,500"
    echo ""
    
    echo -e "${WHITE}Total Operating Costs:${NC} ${YELLOW}Ksh 8,822,675${NC}"
    echo -e "${WHITE}Gross Margin:${NC} ${GREEN}Ksh 1,255,492${NC}"
    echo -e "${WHITE}Gross Margin %:${NC} ${GREEN}11.9%${NC}"
    echo ""
    
    # Key Metrics
    print_section "Key Financial Metrics"
    
    echo -e "${BLUE}NPV (Net Present Value):${NC} ${GREEN}Positive${NC}"
    echo -e "${BLUE}IRR (Internal Rate of Return):${NC} ${GREEN}>20%${NC}"
    echo -e "${BLUE}Payback Period:${NC} ${GREEN}4-5 years${NC}"
    echo -e "${BLUE}ROE (Return on Equity):${NC} ${GREEN}21.5% (Year 8)${NC}"
    echo -e "${BLUE}ROA (Return on Assets):${NC} ${GREEN}17.9% (Year 8)${NC}"
    echo ""
    
    print_success "Financial analysis completed"
    
    read -p "Press Enter to continue to Phase 8..."
}

# ============================================
# PHASE 8: RISK MANAGEMENT & SWOT
# ============================================

phase_risk_swot() {
    print_header "PHASE 8: RISK MANAGEMENT & SWOT ANALYSIS"
    
    print_info "Identifying risks and strategic positioning..."
    echo ""
    
    # Risk Assessment
    print_section "Risk Assessment & Mitigation"
    
    echo -e "${BLUE}1. Market Risks (High)${NC}"
    echo -e "   Mitigation:"
    echo -e "   • Thorough market research"
    echo -e "   • Product diversification"
    echo -e "   • Consistent market supply"
    echo ""
    
    echo -e "${BLUE}2. Disease Management (High)${NC}"
    echo -e "   Mitigation:"
    echo -e "   • Strict biosecurity measures"
    echo -e "   • Comprehensive vaccination schedule"
    echo -e "   • Contingency and disaster plans"
    echo ""
    
    echo -e "${BLUE}3. Feed Costs (High)${NC}"
    echo -e "   Mitigation:"
    echo -e "   • In-house feed formulation"
    echo -e "   • Long-term supplier contracts"
    echo -e "   • Feed efficiency monitoring"
    echo ""
    
    echo -e "${BLUE}4. Environmental Risks (Medium)${NC}"
    echo -e "   Mitigation:"
    echo -e "   • Climate control systems"
    echo -e "   • Contingency plans for extreme weather"
    echo -e "   • Biogas from poultry waste"
    echo ""
    
    echo -e "${BLUE}5. Financial Risks (High)${NC}"
    echo -e "   Mitigation:"
    echo -e "   • Detailed budgeting"
    echo -e "   • Hedging strategies"
    echo -e "   • Emergency fund"
    echo -e "   • Insurance coverage"
    echo ""
    
    # SWOT Analysis
    print_section "SWOT Analysis"
    
    echo -e "${GREEN}Strengths:${NC}"
    echo -e "  • Healthy relationships with major players"
    echo -e "  • State-of-the-art modern facilities"
    echo -e "  • Efficient production systems"
    echo -e "  • Family-owned with shared vision"
    echo ""
    
    echo -e "${YELLOW}Weaknesses:${NC}"
    echo -e "  • New commercial farm"
    echo -e "  • Initial brand awareness needed"
    echo -e "  • Market penetration takes time"
    echo ""
    
    echo -e "${BLUE}Opportunities:${NC}"
    echo -e "  • Growing demand for poultry products"
    echo -e "  • Underserved coastal region"
    echo -e "  • Export potential"
    echo -e "  • Value-added products"
    echo ""
    
    echo -e "${RED}Threats:${NC}"
    echo -e "  • Global economic downturn"
    echo -e "  • Natural disasters (droughts, epidemics)"
    echo -e "  • Unfavorable government policies"
    echo -e "  • Local competition"
    echo ""
    
    print_success "Risk management and SWOT completed"
    
    read -p "Press Enter to continue to Phase 9..."
}

# ============================================
# PHASE 9: SUSTAINABILITY & SOCIAL IMPACT
# ============================================

phase_sustainability() {
    print_header "PHASE 9: SUSTAINABILITY & SOCIAL IMPACT"
    
    print_info "Measuring environmental and social impact..."
    echo ""
    
    # Environmental
    print_section "Environmental Sustainability"
    
    echo -e "${BLUE}1. Waste Management:${NC}"
    echo -e "   • Poultry litter → Biogas"
    echo -e "   • Poultry litter → Farm manure"
    echo -e "   • Proper drainage systems"
    echo -e "   • Zero pollution policy"
    echo ""
    
    echo -e "${BLUE}2. Water Conservation:${NC}"
    echo -e "   • Rainwater harvesting systems"
    echo -e "   • Efficient irrigation techniques"
    echo -e "   • Regular water quality monitoring"
    echo ""
    
    echo -e "${BLUE}3. Energy Efficiency:${NC}"
    echo -e "   • Solar energy installation"
    echo -e "   • Energy-saving equipment"
    echo -e "   • Biogas from poultry waste"
    echo ""
    
    echo -e "${BLUE}4. Certifications:${NC}"
    echo -e "   • NEMA License compliance"
    echo -e "   • Environmental Impact Assessment (EIA)"
    echo -e "   • Environmental Audit"
    echo ""
    
    # Social Impact
    print_section "Social Impact & Community Development"
    
    echo -e "${BLUE}1. Employment Generation:${NC}"
    echo -e "   • Direct employment: ${WHITE}52+ positions${NC}"
    echo -e "   • Indirect employment: 3x multiplier"
    echo -e "   • Skill development programs"
    echo ""
    
    echo -e "${BLUE}2. Gender Considerations:${NC}"
    echo -e "   • Equal employment opportunities"
    echo -e "   • Training and capacity building"
    echo -e "   • Engagement with local women's groups"
    echo -e "   • Women-owned supplier diversity"
    echo ""
    
    echo -e "${BLUE}3. Youth Empowerment:${NC}"
    echo -e "   • Youth employment opportunities"
    echo -e "   • Youth-owned supplier diversity"
    echo -e "   • Training and mentorship"
    echo ""
    
    echo -e "${BLUE}4. Food Security:${NC}"
    echo -e "   • Supply of high-quality poultry products"
    echo -e "   • Reducing reliance on imports"
    echo -e "   • Local economy boost"
    echo ""
    
    print_success "Sustainability and social impact initiatives established"
    
    read -p "Press Enter to continue to Phase 10..."
}

# ============================================
# PHASE 10: SUMMARY & ACHIEVEMENTS
# ============================================

phase_summary() {
    print_header "PHASE 10: BUSINESS SUMMARY & ACHIEVEMENTS"
    
    echo -e "${GREEN}╔══════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║${NC}          ${WHITE}AJ POULTRY LIMITED - BUSINESS COMPLETE${NC}          ${GREEN}║${NC}"
    echo -e "${GREEN}║${NC}        ${YELLOW}${COMPANY_TAGLINE}${NC}        ${GREEN}║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════════════════╝${NC}"
    
    echo ""
    
    # Business Summary
    print_section "Business Summary"
    
    echo -e "${BLUE}Company:${NC} ${COMPANY_NAME}"
    echo -e "${BLUE}Location:${NC} ${LOCATION}"
    echo -e "${BLUE}Registration:${NC} ${REGISTRATION}"
    echo -e "${BLUE}Incorporation:${NC} ${INCORPORATION}"
    echo -e "${BLUE}Land:${NC} ${LAND_ACRES} acres"
    echo ""
    
    # Production Capacity
    print_section "Production Capacity"
    
    echo -e "${BLUE}Current:${NC}"
    echo -e "  • Layers: ${WHITE}50,000 birds${NC}"
    echo -e "  • Broilers: ${WHITE}20,000 birds${NC}"
    echo -e "  • Daily egg production: ~45,000 eggs"
    echo -e "  • Monthly broiler production: 25,200 kg"
    echo ""
    
    echo -e "${BLUE}Target (Year 5):${NC}"
    echo -e "  • Layers: ${WHITE}300,000 birds${NC}"
    echo -e "  • Broilers: ${WHITE}80,000 birds${NC}"
    echo -e "  • Kienyeji: ${WHITE}10,000 birds${NC}"
    echo ""
    
    # Financial Summary
    print_section "Financial Summary"
    
    echo -e "${BLUE}Investment:${NC}"
    echo -e "  • Total Capital: ${WHITE}Ksh $(printf "%'d" $TOTAL_CAPITAL)${NC}"
    echo -e "  • Equity: ${WHITE}Ksh $(printf "%'d" $EQUITY_INVESTED)${NC}"
    echo -e "  • Loan: ${WHITE}Ksh $(printf "%'d" $LOAN_REQUESTED)${NC}"
    echo ""
    
    echo -e "${BLUE}Revenue (Year 5):${NC}"
    echo -e "  • Total Revenue: ${WHITE}Ksh 985,740,000${NC}"
    echo -e "  • Net Earnings: ${WHITE}Ksh 159,054,978${NC}"
    echo ""
    
    echo -e "${BLUE}Key Metrics:${NC}"
    echo -e "  • NPV: ${GREEN}Positive${NC}"
    echo -e "  • IRR: ${GREEN}>20%${NC}"
    echo -e "  • ROI: ${GREEN}High${NC}"
    echo ""
    
    # Social Impact
    print_section "Social Impact"
    
    echo -e "  • Direct Employment: ${WHITE}52+ jobs${NC}"
    echo -e "  • Indirect Employment: ${WHITE}3x multiplier${NC}"
    echo -e "  • Women & Youth Empowerment: ${WHITE}Active${NC}"
    echo -e "  • Food Security: ${WHITE}Enhanced${NC}"
    echo -e "  • Local Economy: ${WHITE}Boosted${NC}"
    echo ""
    
    # Congratulations
    echo -e "${GREEN}════════════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}AJ Poultry Limited is fully operational and ready for growth${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Sustainable farming practices implemented${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Modern technology and equipment deployed${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Comprehensive value addition in place${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Multi-channel marketing strategy active${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Strong financial projections${NC}"
    echo -e "${GREEN}✓${NC} ${WHITE}Positive community and environmental impact${NC}"
    echo -e "${GREEN}════════════════════════════════════════════════════════════════${NC}"
    echo ""
    
    echo -e "${YELLOW}The Gold Standard of Poultry Flavor${NC}"
    echo -e "${BLUE}AJ Poultry Limited - Building Sustainable Prosperity${NC}"
    echo ""
    
    read -p "Press Enter to exit..."
}

# ============================================
# MAIN EXECUTION
# ============================================

main() {
    # Check if running on macOS/Linux
    if [[ "$OSTYPE" == "darwin"* ]] || [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Check if bc is installed
        if ! command -v bc &> /dev/null; then
            echo "bc is required for this script. Installing..."
            if [[ "$OSTYPE" == "darwin"* ]]; then
                brew install bc
            else
                sudo apt-get install bc -y
            fi
        fi
    fi
    
    # Check if we're in the right directory
    if [[ ! -f "manage.py" ]] && [[ ! -f "requirements.txt" ]]; then
        echo -e "${YELLOW}Note: This script simulates the business process, not a Django project.${NC}"
        echo -e "${YELLOW}Running standalone business simulation...${NC}"
        echo ""
    fi
    
    # Execute all phases
    introduction
    phase_setup
    phase_breeding
    phase_feeds
    phase_health
    phase_production
    phase_marketing
    phase_financial
    phase_risk_swot
    phase_sustainability
    phase_summary
    
    echo -e "${GREEN}Business process simulation complete!${NC}"
    echo -e "${BLUE}AJ Poultry Limited - The Gold Standard of Poultry Flavor${NC}"
}

# Run the main function
main