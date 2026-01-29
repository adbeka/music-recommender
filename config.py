import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration settings for the music recommender"""
    
    # Spotify API credentials
    SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID', '')
    SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET', '')
    SPOTIFY_REDIRECT_URI = os.getenv('SPOTIFY_REDIRECT_URI', 'http://localhost:5000/callback')
    
    # Flask settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # Recommendation settings
    DEFAULT_RECOMMENDATIONS_COUNT = 10
    MIN_CONFIDENCE_THRESHOLD = 0.3
    
    # Data paths
    DATA_DIR = 'data'
    USER_PREFERENCES_FILE = os.path.join(DATA_DIR, 'user_preferences.json')
    CACHE_FILE = os.path.join(DATA_DIR, 'spotify_cache.json')
