"""
Configuration settings for the Agriculture Intelligence System.
Loads settings from environment variables with defaults.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application configuration settings."""

    # API Configuration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    # Agno framework uses GOOGLE_API_KEY
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", GEMINI_API_KEY)
    AGENT_MODEL = "gemini-2.0-flash"

    # Set the environment variable for Agno to use
    if GEMINI_API_KEY:
        os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

    # Server Configuration
    API_HOST = os.getenv("API_HOST", "localhost")
    API_PORT = int(os.getenv("API_PORT", 8086))

    # Database Configuration
    DB_FILE = os.getenv("DATABASE", "agriculture.db")

    # Application Configuration
    APP_NAME = "Agriculture Intelligence System"
    APP_VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Agriculture-specific Configuration
    DEFAULT_UNIT_SYSTEM = os.getenv("DEFAULT_UNIT_SYSTEM", "METRIC")  # METRIC or IMPERIAL
    DEFAULT_CURRENCY = os.getenv("DEFAULT_CURRENCY", "USD")
    CROP_ROTATION_YEARS = int(os.getenv("CROP_ROTATION_YEARS", "3"))
    SOIL_TEST_FREQUENCY_MONTHS = int(os.getenv("SOIL_TEST_FREQUENCY_MONTHS", "6"))

    # Environmental defaults
    AVERAGE_RAINFALL_INCHES = float(os.getenv("AVERAGE_RAINFALL_INCHES", "40"))
    GROWING_SEASON_DAYS = int(os.getenv("GROWING_SEASON_DAYS", "180"))

    @classmethod
    def validate(cls):
        """Validate critical configuration settings."""
        if not cls.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not set in environment variables")
        return True


# Create a singleton instance
settings = Settings()
