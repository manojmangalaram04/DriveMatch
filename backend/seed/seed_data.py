# Realistic (approximate, for demo purposes) Indian market catalog data.
# price_min/price_max are in INR Lakhs (ex-showroom).

BRANDS = [
    {"name": "Maruti Suzuki", "country_origin": "India"},
    {"name": "Hyundai", "country_origin": "South Korea"},
    {"name": "Tata", "country_origin": "India"},
    {"name": "Mahindra", "country_origin": "India"},
    {"name": "Kia", "country_origin": "South Korea"},
    {"name": "Toyota", "country_origin": "Japan"},
    {"name": "Honda", "country_origin": "Japan"},
    {"name": "Skoda", "country_origin": "Czech Republic"},
    {"name": "Volkswagen", "country_origin": "Germany"},
    {"name": "MG", "country_origin": "UK/China"},
    {"name": "Renault", "country_origin": "France"},
    {"name": "Nissan", "country_origin": "Japan"},
]

# fields: brand, model_name, variant, price_min, price_max, condition_type, fuel_type,
# transmission, body_type, seating_capacity, boot_space_litres, mileage_kmpl,
# city_suitability_score, highway_suitability_score, safety_rating, performance_score,
# avg_service_cost_annual, resale_value_score

CARS = [
    # Maruti Suzuki
    ("Maruti Suzuki", "Alto K10", "VXi", 4.5, 6.2, "New", "Petrol", "Manual", "Hatchback", 5, 214, 24.4, 9, 5, 2, 3, 6000, 7),
    ("Maruti Suzuki", "WagonR", "VXi", 5.8, 7.5, "New", "Petrol", "Manual", "Hatchback", 5, 341, 24.3, 9, 6, 2, 3, 6500, 7),
    ("Maruti Suzuki", "WagonR CNG", "LXi CNG", 6.5, 8.0, "New", "CNG", "Manual", "Hatchback", 5, 280, 34.0, 8, 6, 2, 3, 6000, 7),
    ("Maruti Suzuki", "Swift", "ZXi", 6.5, 9.5, "New", "Petrol", "Manual", "Hatchback", 5, 268, 22.4, 9, 7, 3, 5, 7000, 8),
    ("Maruti Suzuki", "Swift", "ZXi AMT", 7.5, 10.2, "New", "Petrol", "AMT", "Hatchback", 5, 268, 22.4, 9, 7, 3, 5, 7200, 8),
    ("Maruti Suzuki", "Baleno", "Alpha", 8.5, 11.5, "New", "Petrol", "Manual", "Hatchback", 5, 318, 22.9, 8, 7, 3, 5, 7500, 8),
    ("Maruti Suzuki", "Dzire", "ZXi+", 8.0, 11.0, "New", "Petrol", "AMT", "Sedan", 5, 378, 22.6, 8, 7, 3, 5, 7500, 8),
    ("Maruti Suzuki", "Brezza", "ZXi+", 10.5, 14.0, "New", "Petrol", "Automatic", "SUV", 5, 328, 19.8, 8, 8, 4, 6, 9000, 8),
    ("Maruti Suzuki", "Ertiga", "ZXi+", 10.0, 13.5, "New", "Petrol", "Automatic", "MPV", 7, 550, 19.3, 7, 8, 4, 5, 9500, 7),
    ("Maruti Suzuki", "XL6", "Alpha", 11.5, 14.5, "New", "Petrol", "Automatic", "MPV", 6, 550, 19.3, 7, 8, 4, 5, 9800, 7),
    ("Maruti Suzuki", "Fronx", "Alpha Turbo", 9.5, 13.5, "New", "Petrol", "Automatic", "SUV", 5, 308, 21.5, 8, 8, 4, 6, 8500, 8),
    ("Maruti Suzuki", "Grand Vitara", "Alpha Hybrid", 15.0, 19.5, "New", "Hybrid", "Automatic", "SUV", 5, 373, 27.9, 8, 9, 5, 6, 10000, 8),

    # Hyundai
    ("Hyundai", "Grand i10 Nios", "Sportz", 6.5, 8.8, "New", "Petrol", "Manual", "Hatchback", 5, 260, 20.7, 8, 6, 3, 5, 7000, 7),
    ("Hyundai", "i20", "Asta", 8.5, 11.8, "New", "Petrol", "Manual", "Hatchback", 5, 311, 20.3, 8, 7, 4, 6, 7800, 8),
    ("Hyundai", "i20", "Asta DCT", 9.5, 12.8, "New", "Petrol", "DCT", "Hatchback", 5, 311, 19.7, 8, 7, 4, 7, 8200, 8),
    ("Hyundai", "Aura", "SX", 8.0, 10.5, "New", "Petrol", "AMT", "Sedan", 5, 402, 20.5, 8, 7, 3, 5, 7600, 7),
    ("Hyundai", "Exter", "SX(O)", 9.0, 13.0, "New", "Petrol", "Automatic", "SUV", 5, 391, 19.4, 8, 7, 5, 5, 8500, 8),
    ("Hyundai", "Venue", "SX(O)", 9.5, 13.5, "New", "Petrol", "Automatic", "SUV", 5, 350, 18.2, 8, 8, 5, 7, 9200, 8),
    ("Hyundai", "Venue", "SX(O) Diesel", 10.5, 14.0, "New", "Diesel", "Manual", "SUV", 5, 350, 24.0, 7, 9, 5, 7, 9500, 8),
    ("Hyundai", "Creta", "SX(O)", 15.5, 20.5, "New", "Petrol", "Automatic", "SUV", 5, 433, 17.4, 8, 9, 5, 7, 11000, 9),
    ("Hyundai", "Creta", "SX(O) Diesel", 17.0, 21.5, "New", "Diesel", "Automatic", "SUV", 5, 433, 20.2, 7, 9, 5, 7, 11500, 9),
    ("Hyundai", "Verna", "SX(O)", 13.5, 17.0, "New", "Petrol", "Automatic", "Sedan", 5, 528, 20.4, 8, 8, 5, 7, 10000, 8),
    ("Hyundai", "Alcazar", "Signature 7S", 18.0, 23.5, "New", "Petrol", "Automatic", "SUV", 7, 180, 14.4, 7, 9, 5, 7, 12000, 8),

    # Tata
    ("Tata", "Tiago", "XZ+", 6.5, 8.8, "New", "Petrol", "Manual", "Hatchback", 5, 242, 19.0, 8, 6, 5, 5, 7000, 7),
    ("Tata", "Tiago EV", "XZ+ LR", 9.0, 12.0, "New", "Electric", "Automatic", "Hatchback", 5, 240, 0.0, 9, 6, 5, 6, 4000, 6),
    ("Tata", "Altroz", "XZ+", 8.5, 11.5, "New", "Petrol", "Manual", "Hatchback", 5, 345, 19.3, 8, 7, 5, 5, 7500, 7),
    ("Tata", "Punch", "Creative Camo", 8.5, 11.5, "New", "Petrol", "AMT", "SUV", 5, 366, 18.8, 8, 7, 5, 5, 7800, 8),
    ("Tata", "Nexon", "Fearless+", 12.5, 16.0, "New", "Petrol", "Automatic", "SUV", 5, 382, 17.3, 8, 8, 5, 7, 9500, 8),
    ("Tata", "Nexon", "Fearless+ Diesel", 13.5, 17.0, "New", "Diesel", "Manual", "SUV", 5, 382, 23.2, 7, 9, 5, 6, 9800, 8),
    ("Tata", "Nexon EV", "Empowered LR", 16.5, 19.5, "New", "Electric", "Automatic", "SUV", 5, 350, 0.0, 9, 7, 5, 7, 4500, 7),
    ("Tata", "Harrier", "Fearless+", 22.0, 27.0, "New", "Diesel", "Automatic", "SUV", 5, 445, 16.8, 6, 9, 5, 7, 13000, 8),
    ("Tata", "Safari", "Fearless+ 7S", 23.0, 28.5, "New", "Diesel", "Automatic", "SUV", 7, 447, 16.1, 6, 9, 5, 7, 13500, 8),

    # Mahindra
    ("Mahindra", "Bolero", "B6", 9.5, 12.0, "New", "Diesel", "Manual", "SUV", 7, 384, 16.0, 6, 8, 3, 6, 9000, 7),
    ("Mahindra", "XUV300", "W8(O)", 10.5, 14.0, "New", "Petrol", "Manual", "SUV", 5, 257, 17.5, 8, 7, 5, 6, 9200, 7),
    ("Mahindra", "Bolero Neo", "N10", 10.0, 12.5, "New", "Diesel", "Manual", "SUV", 7, 384, 17.1, 6, 8, 4, 5, 9000, 7),
    ("Mahindra", "Scorpio-N", "Z8L", 17.5, 24.0, "New", "Diesel", "Automatic", "SUV", 7, 200, 16.0, 6, 9, 5, 8, 11500, 8),
    ("Mahindra", "XUV700", "AX7L", 22.0, 26.0, "New", "Diesel", "Automatic", "SUV", 7, 240, 16.5, 7, 9, 5, 9, 12500, 9),
    ("Mahindra", "Thar", "LX Hard Top", 14.5, 18.5, "New", "Diesel", "Automatic", "SUV", 4, 190, 15.2, 6, 9, 5, 8, 10500, 8),
    ("Mahindra", "XUV400", "EC Pro", 16.0, 19.0, "New", "Electric", "Automatic", "SUV", 5, 378, 0.0, 8, 7, 5, 7, 4500, 6),

    # Kia
    ("Kia", "Sonet", "GTX+", 10.5, 14.5, "New", "Petrol", "Automatic", "SUV", 5, 385, 18.4, 8, 8, 5, 7, 9200, 8),
    ("Kia", "Seltos", "GTX+", 16.0, 21.0, "New", "Petrol", "Automatic", "SUV", 5, 433, 16.8, 8, 9, 5, 8, 11000, 8),
    ("Kia", "Seltos", "GTX+ Diesel", 17.5, 22.0, "New", "Diesel", "Automatic", "SUV", 5, 433, 19.4, 7, 9, 5, 7, 11500, 8),
    ("Kia", "Carens", "Luxury Plus 7S", 14.5, 19.0, "New", "Petrol", "Automatic", "MPV", 7, 216, 16.4, 7, 8, 5, 6, 10500, 7),

    # Toyota
    ("Toyota", "Glanza", "V", 8.0, 11.0, "New", "Petrol", "Manual", "Hatchback", 5, 318, 22.3, 8, 7, 3, 5, 7500, 8),
    ("Toyota", "Urban Cruiser Taisor", "Alpha Turbo", 9.5, 13.5, "New", "Petrol", "Automatic", "SUV", 5, 308, 21.5, 8, 8, 4, 6, 8500, 8),
    ("Toyota", "Innova Crysta", "ZX Diesel", 22.0, 28.0, "New", "Diesel", "Automatic", "MPV", 7, 300, 14.3, 6, 9, 5, 7, 13500, 9),
    ("Toyota", "Innova Hycross", "ZX Hybrid", 24.0, 30.5, "New", "Hybrid", "Automatic", "MPV", 7, 405, 23.2, 7, 9, 5, 6, 12000, 9),
    ("Toyota", "Fortuner", "Legender 4x4", 38.0, 51.0, "New", "Diesel", "Automatic", "SUV", 7, 296, 12.6, 6, 9, 5, 8, 18000, 9),
    ("Toyota", "Camry", "Hybrid", 45.0, 48.0, "New", "Hybrid", "Automatic", "Sedan", 5, 524, 22.4, 7, 9, 5, 7, 14000, 8),

    # Honda
    ("Honda", "Amaze", "VX CVT", 9.0, 11.5, "New", "Petrol", "CVT", "Sedan", 5, 420, 19.0, 8, 7, 4, 5, 8000, 7),
    ("Honda", "City", "ZX CVT", 14.0, 17.0, "New", "Petrol", "CVT", "Sedan", 5, 506, 18.4, 8, 8, 5, 6, 9500, 8),
    ("Honda", "Elevate", "ZX CVT", 15.0, 19.0, "New", "Petrol", "CVT", "SUV", 5, 458, 16.9, 8, 8, 5, 6, 10000, 7),

    # Skoda / Volkswagen
    ("Skoda", "Slavia", "Ambition 1.5", 14.5, 18.5, "New", "Petrol", "Automatic", "Sedan", 5, 521, 18.7, 8, 9, 5, 7, 11000, 7),
    ("Skoda", "Kushaq", "Style 1.5", 15.5, 19.5, "New", "Petrol", "Automatic", "SUV", 5, 385, 18.2, 8, 9, 5, 7, 11200, 7),
    ("Volkswagen", "Virtus", "GT Plus", 15.0, 19.0, "New", "Petrol", "DCT", "Sedan", 5, 521, 19.4, 8, 9, 5, 7, 11000, 7),
    ("Volkswagen", "Taigun", "GT Plus", 16.0, 20.5, "New", "Petrol", "DCT", "SUV", 5, 385, 18.7, 8, 9, 5, 8, 11500, 7),

    # MG
    ("MG", "Astor", "Sharp", 14.5, 18.0, "New", "Petrol", "CVT", "SUV", 5, 448, 15.3, 7, 8, 5, 6, 10500, 6),
    ("MG", "Hector", "Sharp Pro", 18.0, 23.0, "New", "Petrol", "Automatic", "SUV", 5, 587, 13.7, 6, 8, 5, 6, 11500, 6),
    ("MG", "Comet EV", "Pace", 7.5, 9.8, "New", "Electric", "Automatic", "Hatchback", 4, 65, 0.0, 9, 4, 3, 4, 3500, 5),
    ("MG", "ZS EV", "Excite", 18.5, 25.0, "New", "Electric", "Automatic", "SUV", 5, 448, 0.0, 8, 8, 5, 7, 5000, 6),

    # Renault / Nissan
    ("Renault", "Kwid", "RXT", 4.7, 6.0, "New", "Petrol", "Manual", "Hatchback", 5, 300, 22.0, 8, 5, 2, 3, 6000, 6),
    ("Renault", "Triber", "RXZ", 6.5, 9.0, "New", "Petrol", "Manual", "MPV", 7, 174, 20.0, 7, 6, 4, 4, 7000, 6),
    ("Renault", "Kiger", "RXZ Turbo", 8.5, 11.5, "New", "Petrol", "AMT", "SUV", 5, 405, 20.5, 8, 7, 4, 6, 7800, 6),
    ("Nissan", "Magnite", "Tekna Turbo", 8.5, 12.0, "New", "Petrol", "CVT", "SUV", 5, 336, 20.0, 8, 7, 4, 6, 8000, 6),

    # A handful of Used-market examples (condition_type="Used"), slightly lower prices
    ("Maruti Suzuki", "Swift", "VXi (2021)", 5.0, 6.8, "Used", "Petrol", "Manual", "Hatchback", 5, 268, 21.5, 9, 7, 3, 5, 6500, 7),
    ("Hyundai", "Creta", "SX (2020)", 10.5, 13.5, "Used", "Petrol", "Automatic", "SUV", 5, 433, 16.8, 8, 9, 4, 6, 9500, 8),
    ("Honda", "City", "V CVT (2019)", 8.0, 10.5, "Used", "Petrol", "CVT", "Sedan", 5, 506, 17.8, 8, 8, 4, 6, 8000, 7),
    ("Toyota", "Innova Crysta", "GX (2018)", 14.0, 18.0, "Used", "Diesel", "Manual", "MPV", 7, 300, 13.6, 6, 9, 4, 6, 11000, 8),
    ("Tata", "Nexon", "XZ+ (2020)", 8.0, 10.5, "Used", "Diesel", "Manual", "SUV", 5, 382, 22.0, 7, 8, 5, 6, 8000, 7),
]
