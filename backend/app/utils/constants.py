FUEL_TYPES = ["Petrol", "Diesel", "CNG", "Electric", "Hybrid"]
TRANSMISSIONS = ["Manual", "Automatic", "AMT", "CVT", "DCT"]
AUTO_FAMILY = {"Automatic", "AMT", "CVT", "DCT"}
BODY_TYPES = ["SUV", "Sedan", "Hatchback", "MPV", "Coupe"]
CONDITION_TYPES = ["New", "Used"]
PRIORITY_LEVELS = ["Low", "Medium", "High"]
USAGE_TYPES = ["City", "Highway", "Mixed"]

# Priority level -> weight multiplier applied to that rule's base weight
PRIORITY_MULTIPLIER = {"Low": 0.4, "Medium": 1.0, "High": 1.8}

# Boot space priority -> minimum litres threshold used for scoring
BOOT_SPACE_THRESHOLD = {"Low": 250, "Medium": 350, "High": 450}
