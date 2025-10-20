# Store Keeper Portal Configuration Example
# Copy this file to config.py and update the values

import os

class Config:
    """Base configuration class"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here-change-this-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'postgresql://postgres:%23Deno0707@69.197.187.23:5432/abzone'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Application settings
    APP_NAME = 'Store Keeper Portal'
    APP_VERSION = '1.0.0'
    
    # Pagination settings
    PRODUCTS_PER_PAGE = 20
    TRANSACTIONS_PER_PAGE = 20
    
    # Stock settings
    LOW_STOCK_THRESHOLD = 10
    
    # Cloudinary settings for image uploads
    CLOUDINARY_CLOUD_NAME = os.environ.get('CLOUDINARY_CLOUD_NAME') or 'your-cloud-name'
    CLOUDINARY_API_KEY = os.environ.get('CLOUDINARY_API_KEY') or 'your-api-key'
    CLOUDINARY_API_SECRET = os.environ.get('CLOUDINARY_API_SECRET') or 'your-api-secret'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    FLASK_ENV = 'development'

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    FLASK_ENV = 'production'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
