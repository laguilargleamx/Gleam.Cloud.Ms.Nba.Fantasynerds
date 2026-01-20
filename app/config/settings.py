"""
Application configuration loaded from environment variables.
"""
import os
from typing import Optional


class Config:
    """Base configuration class."""
    
    # Flask settings
    FLASK_ENV: str = os.getenv("FLASK_ENV", "development")
    FLASK_DEBUG: bool = os.getenv("FLASK_DEBUG", "1") == "1"
    
    # Application settings
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", "8005"))
    
    # FantasyNerds API settings
    FANTASYNERDS_API_KEY: Optional[str] = os.getenv("FANTASYNERDS_API_KEY")
    FANTASYNERDS_BASE_URL: str = os.getenv("FANTASYNERDS_BASE_URL", "https://api.fantasynerds.com")

