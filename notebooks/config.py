"""
Configuration file for IPEDS WSCUC Analytics Project
Contains constants, file paths, and WSCUC institution parameters
"""

from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed"

# Ensure directories exist
RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)

# WSCUC Region - States and territories
WSCUC_STATES = [
    "CA",  # California
    "HI",  # Hawaii
    "GU",  # Guam
    "AS",  # American Samoa
    "MP",  # Northern Mariana Islands
    "PW",  # Palau
    "FM",  # Federated States of Micronesia
    "MH",  # Marshall Islands
]

# IPEDS Data Parameters
YEARS = list(range(2013, 2024))  # Last 10 years of data
CURRENT_YEAR = 2023

# IPEDS Survey Codes
IPEDS_SURVEYS = {
    "institutional_characteristics": "HD",  # Directory information
    "fall_enrollment": "EF",  # Enrollment
    "graduation_rates": "GR",  # Graduation rates (150% time)
    "completions": "C",  # Completions/degrees awarded
}

# IPEDS Data Center URLs
IPEDS_BASE_URL = "https://nces.ed.gov/ipeds/datacenter/data/"
IPEDS_DATA_CENTER = "https://nces.ed.gov/ipeds/datacenter/"

# Data quality thresholds
MIN_COHORT_SIZE = 25  # Minimum cohort size for grad rate reporting
MIN_ENROLLMENT_FOR_BENCHMARK = 50  # Minimum enrollment for peer comparison

# Sector mappings (IPEDS sector codes)
SECTOR_NAMES = {
    1: "Public, 4-year or above",
    2: "Private nonprofit, 4-year or above",
    3: "Private for-profit, 4-year or above",
    4: "Public, 2-year",
    5: "Private nonprofit, 2-year",
    6: "Private for-profit, 2-year",
    7: "Public, less-than-2-year",
    8: "Private nonprofit, less-than-2-year",
    9: "Private for-profit, less-than-2-year",
}

# Institution level (simplified)
LEVEL_NAMES = {
    1: "4-year",
    2: "2-year",
    3: "Less than 2-year",
}

# Control of institution
CONTROL_NAMES = {
    1: "Public",
    2: "Private nonprofit",
    3: "Private for-profit",
}

# Column name mappings for standardization
COLUMN_MAPPINGS = {
    "UNITID": "unitid",
    "INSTNM": "institution_name",
    "STABBR": "state",
    "SECTOR": "sector",
    "ICLEVEL": "level",
    "CONTROL": "control",
    "OBEREG": "region",
    "LOCALE": "locale",
    "CARNEGIE": "carnegie",
}

# Output file names
OUTPUT_FILES = {
    "dim_institution": "DimInstitution.csv",
    "dim_year": "DimYear.csv",
    "fact_enrollment": "FactEnrollment.csv",
    "fact_grad_rate": "FactGradRate.csv",
}

# Validation rules
VALIDATION_RULES = {
    "max_yoy_change_pct": 50,  # Flag if enrollment changes >50% year-over-year
    "max_grad_rate": 100,  # Maximum graduation rate (%)
    "min_grad_rate": 0,  # Minimum graduation rate (%)
}

print(f"✓ Configuration loaded")
print(f"  - Data paths: {RAW_DATA_PATH}, {PROCESSED_DATA_PATH}")
print(f"  - WSCUC states: {', '.join(WSCUC_STATES)}")
print(f"  - Year range: {min(YEARS)}-{max(YEARS)}")
