import json
from django.core.management.base import BaseCommand
from showroom.models import Floor, Car


FLOORS_DATA = [
    {
        'number': 1,
        'name': 'City & EV Hub',
        'short_title': 'Floor 1',
        'wing_label': 'Ground Level · MG Road Plaza',
        'tagline': 'Nimble urban hatchbacks, compact sedans & zero-emission city EVs built for Bengaluru.',
        'description': (
            'Step directly off the MG Road – Brigade Road pedestrian plaza into our daylight-flooded '
            'ground gallery. Curated for effortless city commuting, metro-link parking, and low running '
            'costs across Bengaluru’s busiest junctions — every vehicle is BS-VI Phase 2 or Zero-Emission EV '
            'certified with on-site DC fast-charging demos.'
        ),
        'theme': 'light',
        'area_sqft': 14500,
        'bay_prefix': 'A',
        'image_static': 'showroom/images/floor1_city.jpg',
        'highlights': [
            'Direct MG Road Plaza Entry',
            '60 kW Public EV Demo Bay',
            'First-Time Buyer Finance Desk',
            'Instant FASTag & HSRP Registration Counter',
        ],
    },
    {
        'number': 2,
        'name': 'SUV & Family Lounge',
        'short_title': 'Floor 2',
        'wing_label': 'Level 01 · Canopy Gallery',
        'tagline': 'Commanding SUVs, strong hybrids & 7-seat family cruisers framed by Bengaluru’s canopy trees.',
        'description': (
            'Glide up the central glass elevator to our warm oak-lined SUV and Family Lounge overlooking '
            'the rain trees of MG Road. Compare weekend highway tourers for Mysuru, Coorg, and Chikkamagaluru '
            'side-by-side with strong hybrid mileage leaders, complete with child-seat ISOFIX demonstrations '
            'and a private family espresso lounge.'
        ),
        'theme': 'warm',
        'area_sqft': 16200,
        'bay_prefix': 'B',
        'image_static': 'showroom/images/floor2_suv.jpg',
        'highlights': [
            'Double-Height Tree Canopy Deck',
            'Private Family Consultation Lounge',
            'Strong Hybrid vs Diesel Cost Advisor',
            'Accessory & Touring Pack Studio',
        ],
    },
    {
        'number': 3,
        'name': 'Executive & Sky Deck',
        'short_title': 'Floor 3',
        'wing_label': 'Level 02 · Twilight Sky Deck',
        'tagline': 'Flagship 4x4 icons, performance sedans & long-range EVs under the Bengaluru skyline.',
        'description': (
            'Reserved at the crown of Guna Cars, the dark basalt Sky Deck celebrates India’s most commanding '
            'flagship machines. Experience panoramic views across central Bengaluru while exploring dual-motor '
            'EVs, turbocharged German sedans, and authentic ladder-frame 4x4 SUVs with white-glove concierge '
            'delivery and bespoke KA registration selection.'
        ),
        'theme': 'dark',
        'area_sqft': 12800,
        'bay_prefix': 'C',
        'image_static': 'showroom/images/floor3_skydeck.jpg',
        'highlights': [
            'Panoramic Bengaluru Skyline Deck',
            'VIP Bespoke Paint & Leather Studio',
            'Private Concierge Delivery Bay',
            'Dedicated EV Home-Charger Survey Team',
        ],
    },
]


CARS_DATA = [
    # ─── FLOOR 1: City & EV Hub ───
    {
        'floor_number': 1,
        'bay_code': 'A-01',
        'brand': 'Maruti Suzuki',
        'name': 'Swift',
        'slug': 'maruti-suzuki-swift',
        'variant': 'ZXi+ AMT',
        'body_type': 'Hatchback',
        'fuel_type': 'Petrol',
        'transmission': '5-Speed AMT (AGS)',
        'ex_showroom_price': 899000,
        'engine_or_battery': '1.2L Z12E 3-Cyl Petrol',
        'power_output': '82 PS',
        'torque_output': '112 Nm',
        'mileage_or_range': '25.75 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 265,
        'airbags': 6,
        'safety_rating': '6 Airbags Std · ESP + Hill Hold',
        'emission_standard': 'BS-VI Phase 2 (RDE / E20)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Sizzling Red', 'hex': '#B91C1C'},
            {'name': 'Luster Blue', 'hex': '#1E40AF'},
            {'name': 'Pearl Arctic White', 'hex': '#F1F5F9'},
            {'name': 'Magma Grey', 'hex': '#475569'},
        ],
        'key_features': [
            '9-inch SmartPlay Pro+ Touchscreen',
            'Wireless Apple CarPlay & Android Auto',
            'LED Projector Headlamps with DRLs',
            'Wireless Phone Charger',
            'Auto Climate Control & Rear AC Vents',
            '6 Airbags, ESC & Hill Hold Assist',
        ],
        'image_static': 'showroom/images/car_swift.jpg',
        'accent_color': '#B91C1C',
        'is_featured': True,
        'summary': (
            'India’s favourite urban hatchback re-engineered with the ultra-efficient Z12E petrol engine, '
            '6 standard airbags, and effortless city maneuverability tailored for Bengaluru’s tight lanes '
            'and outer-ring-road commutes.'
        ),
    },
    {
        'floor_number': 1,
        'bay_code': 'A-02',
        'brand': 'Tata Motors',
        'name': 'Punch EV',
        'slug': 'tata-punch-ev',
        'variant': 'Empowered+ LR',
        'body_type': 'Compact SUV',
        'fuel_type': 'Electric',
        'transmission': 'Single-Speed EV Auto',
        'ex_showroom_price': 1429000,
        'engine_or_battery': '35 kWh IP67 LFP Battery',
        'power_output': '122 PS',
        'torque_output': '190 Nm',
        'mileage_or_range': '421 km (MIDC)',
        'seating_capacity': 5,
        'boot_space_litres': 366,
        'airbags': 6,
        'safety_rating': '5-Star Bharat NCAP',
        'emission_standard': 'Zero Emission (EV)',
        'legal_cert': 'CMVR / ICAT EV Approved · KA EV Green Plate Ready',
        'colors': [
            {'name': 'Empowered Oxide', 'hex': '#9CA3AF'},
            {'name': 'Seaweed Green', 'hex': '#2E5E4E'},
            {'name': 'Pristine White', 'hex': '#F8FAFC'},
            {'name': 'Daytona Grey', 'hex': '#52525B'},
        ],
        'key_features': [
            '10.25-inch HD Harman Touchscreen',
            '360° Surround View Camera & Blind Spot View',
            'Ventilated Front Seats & Electric Sunroof',
            'DC Fast Charging (10–80% in 56 mins)',
            'Multi-Mode Regenerative Braking Paddles',
            'Electronic Parking Brake with Auto Hold',
        ],
        'image_static': 'showroom/images/car_punch_ev.jpg',
        'accent_color': '#0F7A53',
        'is_featured': True,
        'summary': (
            'Built on Tata’s dedicated acti.ev architecture, the 5-star Bharat NCAP Punch EV blends compact '
            'footprint with SUV stance, 421 km claimed range, and Karnataka EV policy road-tax savings.'
        ),
    },
    {
        'floor_number': 1,
        'bay_code': 'A-03',
        'brand': 'Hyundai',
        'name': 'i20 N Line',
        'slug': 'hyundai-i20-n-line',
        'variant': 'N8 Turbo DCT',
        'body_type': 'Hatchback',
        'fuel_type': 'Petrol',
        'transmission': '7-Speed DCT Auto',
        'ex_showroom_price': 1252000,
        'engine_or_battery': '1.0L Turbo GDi Petrol',
        'power_output': '120 PS',
        'torque_output': '172 Nm',
        'mileage_or_range': '20.0 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 311,
        'airbags': 6,
        'safety_rating': '6 Airbags Std · All-4 Disc Brakes',
        'emission_standard': 'BS-VI Phase 2 (RDE / E20)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Thunder Blue', 'hex': '#1D4ED8'},
            {'name': 'Atlas White', 'hex': '#F8FAFC'},
            {'name': 'Titan Grey', 'hex': '#64748B'},
            {'name': 'Abyss Black', 'hex': '#111827'},
        ],
        'key_features': [
            'Bose 7-Speaker Premium Audio System',
            'Sporty Twin-Tip Exhaust & Red Brake Calipers',
            '10.25-inch Connected Navigation System',
            'All-4 Disc Brakes & Tuned Suspension',
            'Dashcam with Dual Camera',
            'Paddle Shifters & Electric Sunroof',
        ],
        'image_static': 'showroom/images/car_i20_nline.jpg',
        'accent_color': '#1D4ED8',
        'is_featured': False,
        'summary': (
            'India’s enthusiast-tuned hot hatchback with a punchy 1.0L Turbo GDi, lightning-quick 7-speed DCT, '
            'retuned steering feedback, and all-four disc brakes for spirited Nandi Hills sunrise runs.'
        ),
    },
    {
        'floor_number': 1,
        'bay_code': 'A-04',
        'brand': 'Honda',
        'name': 'Amaze',
        'slug': 'honda-amaze',
        'variant': 'ZX CVT',
        'body_type': 'Compact Sedan',
        'fuel_type': 'Petrol',
        'transmission': 'CVT Automatic',
        'ex_showroom_price': 1090000,
        'engine_or_battery': '1.2L i-VTEC Petrol',
        'power_output': '90 PS',
        'torque_output': '110 Nm',
        'mileage_or_range': '19.46 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 416,
        'airbags': 6,
        'safety_rating': 'Honda Sensing ADAS · 6 Airbags',
        'emission_standard': 'BS-VI Phase 2 (RDE / E20)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Obsidian Blue Pearl', 'hex': '#1E3A8A'},
            {'name': 'Platinum White Pearl', 'hex': '#F1F5F9'},
            {'name': 'Radiant Red Metallic', 'hex': '#991B1B'},
            {'name': 'Meteoroid Grey', 'hex': '#4B5563'},
        ],
        'key_features': [
            'Honda Sensing Level-2 ADAS Suite',
            'LaneWatch Camera & Rear Multi-Angle Cam',
            '8-inch Floating Display with Wireless CarPlay',
            'Smooth CVT with Paddle Shifters',
            '416L Spacious Airport-Ready Boot',
            'LED Projector Headlamps & Auto AC',
        ],
        'image_static': 'showroom/images/car_amaze.jpg',
        'accent_color': '#1E3A8A',
        'is_featured': False,
        'summary': (
            'Refined Japanese compact sedan offering the segment’s first camera-based ADAS safety suite, '
            'silky CVT smoothness in Silk Board traffic, and generous 416L luggage capacity.'
        ),
    },

    # ─── FLOOR 2: SUV & Family Lounge ───
    {
        'floor_number': 2,
        'bay_code': 'B-01',
        'brand': 'Hyundai',
        'name': 'Creta',
        'slug': 'hyundai-creta',
        'variant': 'SX(O) Turbo DCT',
        'body_type': 'Mid-Size SUV',
        'fuel_type': 'Petrol',
        'transmission': '7-Speed DCT Auto',
        'ex_showroom_price': 2015000,
        'engine_or_battery': '1.5L Turbo GDi Petrol',
        'power_output': '160 PS',
        'torque_output': '253 Nm',
        'mileage_or_range': '18.4 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 433,
        'airbags': 6,
        'safety_rating': 'SmartSense Level-2 ADAS · 6 Airbags',
        'emission_standard': 'BS-VI Phase 2 (RDE / E20)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Robust Emerald Pearl', 'hex': '#14532D'},
            {'name': 'Atlas White', 'hex': '#F8FAFC'},
            {'name': 'Titan Grey', 'hex': '#64748B'},
            {'name': 'Abyss Black', 'hex': '#0F172A'},
        ],
        'key_features': [
            'Dual 10.25-inch Integrated Panoramic Screens',
            'Voice-Enabled Panoramic Sunroof',
            '19-Feature Level-2 ADAS Safety Suite',
            'Bose 8-Speaker Sound System',
            'Dual-Zone Auto Climate Control',
            'Ventilated Front Seats & 360° Camera',
        ],
        'image_static': 'showroom/images/car_creta.jpg',
        'accent_color': '#14532D',
        'is_featured': True,
        'summary': (
            'Bengaluru’s benchmark mid-size SUV combining effortless 160 PS turbo performance, a hushed '
            'dual-screen cabin, Level-2 ADAS, and panoramic comfort built for daily office runs and weekend escapes.'
        ),
    },
    {
        'floor_number': 2,
        'bay_code': 'B-02',
        'brand': 'Mahindra',
        'name': 'XUV700',
        'slug': 'mahindra-xuv700',
        'variant': 'AX7L Diesel AT AWD',
        'body_type': '7-Seat SUV',
        'fuel_type': 'Diesel',
        'transmission': '6-Speed Torque Converter AT',
        'ex_showroom_price': 2574000,
        'engine_or_battery': '2.2L mHawk Turbo Diesel',
        'power_output': '185 PS',
        'torque_output': '450 Nm',
        'mileage_or_range': '16.6 km/l (ARAI)',
        'seating_capacity': 7,
        'boot_space_litres': 240,
        'airbags': 7,
        'safety_rating': '5-Star Global NCAP',
        'emission_standard': 'BS-VI Phase 2 (RDE / AdBlue)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Midnight Black', 'hex': '#111827'},
            {'name': 'Everest White', 'hex': '#F8FAFC'},
            {'name': 'Dazzling Silver', 'hex': '#94A3B8'},
            {'name': 'Napoli Red', 'hex': '#7F1D1D'},
        ],
        'key_features': [
            'Intelligent All-Wheel Drive (AWD)',
            'Sony 12-Speaker 3D Immersive Audio',
            'Skyroof Panoramic Sunroof',
            'AdrenoX Dual 10.25-inch Cockpit Displays',
            'Level-2 ADAS with Adaptive Cruise Control',
            'Flush Smart Door Handles & Ventilated Seats',
        ],
        'image_static': 'showroom/images/car_xuv700.jpg',
        'accent_color': '#334155',
        'is_featured': True,
        'summary': (
            'India’s flagship 5-star Global NCAP 7-seat family SUV delivering 450 Nm of highway authority, '
            'all-wheel-drive confidence for Western Ghats monsoons, and a Sony 3D acoustic cabin.'
        ),
    },
    {
        'floor_number': 2,
        'bay_code': 'B-03',
        'brand': 'Maruti Suzuki',
        'name': 'Grand Vitara',
        'slug': 'maruti-suzuki-grand-vitara',
        'variant': 'Alpha+ Strong Hybrid e-CVT',
        'body_type': 'Mid-Size SUV',
        'fuel_type': 'Strong Hybrid',
        'transmission': 'e-CVT Automatic',
        'ex_showroom_price': 1993000,
        'engine_or_battery': '1.5L Atkinson Hybrid + Electric',
        'power_output': '116 PS',
        'torque_output': '141 Nm',
        'mileage_or_range': '27.97 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 265,
        'airbags': 6,
        'safety_rating': '6 Airbags Std · All-4 Disc Brakes',
        'emission_standard': 'BS-VI Phase 2 (Self-Charging Hybrid)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Opulent Red', 'hex': '#991B1B'},
            {'name': 'Grandeur Grey', 'hex': '#475569'},
            {'name': 'Celestial Blue', 'hex': '#0369A1'},
            {'name': 'Arctic White', 'hex': '#F8FAFC'},
        ],
        'key_features': [
            'Self-Charging EV Mode for Stop-Go Traffic',
            'Head-Up Display (HUD) & 360° Camera',
            'Panoramic Sunroof & Ventilated Seats',
            'No Plug-In Range Anxiety — 1,200+ km Tank Range',
            '9-inch SmartPlay Pro+ with Suzuki Connect',
            '6 Airbags, TPMS & Hill Descent Control',
        ],
        'image_static': 'showroom/images/car_grand_vitara.jpg',
        'accent_color': '#0369A1',
        'is_featured': False,
        'summary': (
            'Engineered to conquer Bengaluru’s peak-hour crawl silently in pure EV mode while returning '
            'an extraordinary 27.97 km/l without ever needing to hunt for a charging cable.'
        ),
    },
    {
        'floor_number': 2,
        'bay_code': 'B-04',
        'brand': 'Toyota',
        'name': 'Innova Hycross',
        'slug': 'toyota-innova-hycross',
        'variant': 'ZX(O) Strong Hybrid',
        'body_type': '7-Seat MPV',
        'fuel_type': 'Strong Hybrid',
        'transmission': 'e-CVT Automatic',
        'ex_showroom_price': 3098000,
        'engine_or_battery': '2.0L TNGA Strong Hybrid',
        'power_output': '186 PS',
        'torque_output': '206 Nm',
        'mileage_or_range': '23.24 km/l (ARAI)',
        'seating_capacity': 7,
        'boot_space_litres': 300,
        'airbags': 6,
        'safety_rating': '5-Star Bharat NCAP · Toyota Safety Sense',
        'emission_standard': 'BS-VI Phase 2 (Self-Charging Hybrid)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Blackish Ageha Glass', 'hex': '#1E293B'},
            {'name': 'Platinum White Pearl', 'hex': '#F8FAFC'},
            {'name': 'Silver Metallic', 'hex': '#94A3B8'},
            {'name': 'Attitude Black Mica', 'hex': '#09090B'},
        ],
        'key_features': [
            'Powered Ottoman Captain Seats (2nd Row)',
            'Toyota Safety Sense 3.0 ADAS Suite',
            'JBL 9-Speaker Audio with Subwoofer',
            'Panoramic Sunroof with Mood Lighting',
            'Dual-Zone Rear Climate Control',
            'Powered Tailgate & Ventilated Front Seats',
        ],
        'image_static': 'showroom/images/car_hycross.jpg',
        'accent_color': '#52525B',
        'is_featured': False,
        'summary': (
            'The gold standard of multi-generational Indian touring. First-class Ottoman lounge seats, '
            'monocoque ride quality, legendary Toyota dependability, and 23.24 km/l hybrid efficiency.'
        ),
    },

    # ─── FLOOR 3: Executive & Sky Deck ───
    {
        'floor_number': 3,
        'bay_code': 'C-01',
        'brand': 'Mahindra',
        'name': 'Thar Roxx',
        'slug': 'mahindra-thar-roxx',
        'variant': 'AX7L 4x4 Diesel AT',
        'body_type': '4x4 SUV',
        'fuel_type': 'Diesel',
        'transmission': '6-Speed AT · 4XPLOR 4x4',
        'ex_showroom_price': 2249000,
        'engine_or_battery': '2.2L mHawk Diesel',
        'power_output': '175 PS',
        'torque_output': '370 Nm',
        'mileage_or_range': '15.2 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 447,
        'airbags': 6,
        'safety_rating': '5-Star Bharat NCAP',
        'emission_standard': 'BS-VI Phase 2 (RDE / AdBlue)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Tango Red', 'hex': '#B91C1C'},
            {'name': 'Stealth Black', 'hex': '#111315'},
            {'name': 'Forest Green', 'hex': '#1E3F2E'},
            {'name': 'Battleship Grey', 'hex': '#64748B'},
        ],
        'key_features': [
            '4XPLOR Terrain Modes & CrawlSmart Assist',
            'Electronic Locking Rear Differential',
            'Harman Kardon 9-Speaker Audio System',
            'Panoramic Skyroof & Ventilated Leatherette Seats',
            '5-Door Family Usability + 650mm Water Wading',
            'Level-2 ADAS & 360° Off-Road Camera',
        ],
        'image_static': 'showroom/images/car_thar_roxx.jpg',
        'accent_color': '#B86A2E',
        'is_featured': True,
        'summary': (
            'An unmistakable 5-door off-road icon uniting genuine 4x4 hardware with a 5-star Bharat NCAP '
            'structure, panoramic skyroof, and executive everyday refinement for Karnataka adventures.'
        ),
    },
    {
        'floor_number': 3,
        'bay_code': 'C-02',
        'brand': 'Tata Motors',
        'name': 'Harrier EV',
        'slug': 'tata-harrier-ev',
        'variant': 'Empowered QWD 75',
        'body_type': 'Flagship SUV',
        'fuel_type': 'Electric',
        'transmission': 'Dual-Motor AWD EV',
        'ex_showroom_price': 2899000,
        'engine_or_battery': '75 kWh Dual-Motor QWD',
        'power_output': '396 PS',
        'torque_output': '504 Nm',
        'mileage_or_range': '622 km (MIDC)',
        'seating_capacity': 5,
        'boot_space_litres': 502,
        'airbags': 7,
        'safety_rating': '5-Star Bharat NCAP',
        'emission_standard': 'Zero Emission (EV)',
        'legal_cert': 'CMVR / ICAT EV Approved · KA EV Green Plate Ready',
        'colors': [
            {'name': 'Stealth Matte Black', 'hex': '#18181B'},
            {'name': 'Nainital Nocturne', 'hex': '#1E293B'},
            {'name': 'Empowered Oxide', 'hex': '#94A3B8'},
            {'name': 'Pure Grey', 'hex': '#52525B'},
        ],
        'key_features': [
            'Dual-Motor Quad Wheel Drive (0–100 in 6.3s)',
            'Vehicle-to-Load (V2L) & Vehicle-to-Vehicle (V2V)',
            '14.5-inch Samsung Neo QLED Cinematic Display',
            'JBL Black 10-Speaker Dolby Atmos Audio',
            '540° Transparent Bonnet Surround Camera',
            'Auto Park Assist & Level-2 ADAS',
        ],
        'image_static': 'showroom/images/car_harrier_ev.jpg',
        'accent_color': '#0F7A53',
        'is_featured': True,
        'summary': (
            'India’s boldest homegrown flagship electric SUV. Dual-motor QWD performance, 504 Nm instant '
            'torque, over 620 km claimed range, and a theatre-grade QLED lounge overlooking the Sky Deck.'
        ),
    },
    {
        'floor_number': 3,
        'bay_code': 'C-03',
        'brand': 'Volkswagen',
        'name': 'Virtus',
        'slug': 'volkswagen-virtus',
        'variant': 'GT Plus Sport DSG',
        'body_type': 'Performance Sedan',
        'fuel_type': 'Petrol',
        'transmission': '7-Speed DSG Automatic',
        'ex_showroom_price': 1940000,
        'engine_or_battery': '1.5L TSI EVO Turbo Petrol',
        'power_output': '150 PS',
        'torque_output': '250 Nm',
        'mileage_or_range': '19.62 km/l (ARAI)',
        'seating_capacity': 5,
        'boot_space_litres': 521,
        'airbags': 6,
        'safety_rating': '5-Star Global NCAP',
        'emission_standard': 'BS-VI Phase 2 (RDE / E20)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Cherry Red', 'hex': '#991B1B'},
            {'name': 'Carbon Steel Grey', 'hex': '#334155'},
            {'name': 'Deep Black Pearl', 'hex': '#0F172A'},
            {'name': 'Candy White', 'hex': '#F8FAFC'},
        ],
        'key_features': [
            'Active Cylinder Management (ACT) Efficiency',
            'Precision German Chassis & 179mm Ground Clearance',
            '10.1-inch Play Infotainment + Digital Cockpit',
            'Ventilated Leatherette Front Seats & Red Ambient LED',
            '521L Class-Leading Executive Boot',
            '6 Airbags, ESC & Multi-Collision Braking',
        ],
        'image_static': 'showroom/images/car_virtus.jpg',
        'accent_color': '#991B1B',
        'is_featured': False,
        'summary': (
            'Crisp German sedan proportions crafted specifically for Indian roads. The 1.5L TSI EVO paired '
            'with a razor-sharp 7-speed DSG turns every Bengaluru–Mysuru expressway run into theatre.'
        ),
    },
    {
        'floor_number': 3,
        'bay_code': 'C-04',
        'brand': 'Toyota',
        'name': 'Fortuner Legender',
        'slug': 'toyota-fortuner-legender',
        'variant': '4x4 AT Executive',
        'body_type': 'Flagship SUV',
        'fuel_type': 'Diesel',
        'transmission': '6-Speed AT · Sigma 4x4',
        'ex_showroom_price': 4764000,
        'engine_or_battery': '2.8L D-4D Turbo Diesel',
        'power_output': '204 PS',
        'torque_output': '500 Nm',
        'mileage_or_range': '14.4 km/l (ARAI)',
        'seating_capacity': 7,
        'boot_space_litres': 296,
        'airbags': 7,
        'safety_rating': '5-Star ASEAN NCAP · 7 Airbags',
        'emission_standard': 'BS-VI Phase 2 (RDE / AdBlue)',
        'legal_cert': 'CMVR / ARAI Approved · HSRP & FASTag Ready',
        'colors': [
            {'name': 'Platinum White w/ Black Roof', 'hex': '#F8FAFC'},
            {'name': 'Attitude Black Mica', 'hex': '#09090B'},
        ],
        'key_features': [
            'Signature Dual-Tone Catamaran Exterior Styling',
            '500 Nm Torque & Sigma 4x4 Transfer Case',
            '11-Speaker JBL Premium Sound System',
            'Kick-Sensor Powered Tailgate',
            'Ventilated Dual-Tone Leather Seats',
            '7 Airbags, VSC, HAC & Downhill Assist Control',
        ],
        'image_static': 'showroom/images/car_fortuner.jpg',
        'accent_color': '#B86A2E',
        'is_featured': False,
        'summary': (
            'The undisputed status symbol on Karnataka’s highways. A towering 500 Nm diesel flagship with '
            'authentic ladder-frame toughness, crisp dual-tone presence, and executive three-row poise.'
        ),
    },
]


class Command(BaseCommand):
    help = 'Seeds the 3-floor Guna Cars Bengaluru showroom with 12 legal Indian vehicles.'

    def handle(self, *args, **options):
        floor_map = {}
        for fdata in FLOORS_DATA:
            highlights = fdata['highlights']
            defaults = {k: v for k, v in fdata.items() if k not in ('number', 'highlights')}
            defaults['highlights_json'] = json.dumps(highlights)
            floor, _ = Floor.objects.update_or_create(
                number=fdata['number'],
                defaults=defaults,
            )
            floor_map[floor.number] = floor

        created_count = 0
        updated_count = 0
        for cdata in CARS_DATA:
            floor = floor_map[cdata['floor_number']]
            defaults = {
                k: v for k, v in cdata.items()
                if k not in ('floor_number', 'slug', 'colors', 'key_features')
            }
            defaults['floor'] = floor
            defaults['color_options_json'] = json.dumps(cdata['colors'])
            defaults['key_features_json'] = json.dumps(cdata['key_features'])
            _, created = Car.objects.update_or_create(
                slug=cdata['slug'],
                defaults=defaults,
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Guna Cars seeded successfully: {len(floor_map)} floors, '
                f'{created_count} cars created, {updated_count} cars updated.'
            )
        )
