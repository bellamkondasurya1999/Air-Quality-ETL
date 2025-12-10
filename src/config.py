# src/config.py

BASE_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

# Default coordinates: Berlin (from your example URL)
DEFAULT_LATITUDE = 52.52
DEFAULT_LONGITUDE = 13.41

# We’ll start with these hourly variables
DEFAULT_HOURLY_VARS = ["birch_pollen", "grass_pollen"]

# Where to dump outputs
OUTPUT_DIR = "data"
