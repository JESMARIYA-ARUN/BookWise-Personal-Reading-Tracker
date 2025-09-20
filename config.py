# config.py
# -----------------------------
# Configuration file for Flask app
# Contains database URI, secret key, and SQLAlchemy settings
# -----------------------------
import os

class Config:
    # Secret key for sessions & flash messages
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your_secret_key')
    
    # PostgreSQL database URI
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 'postgresql://postgres:jesus123@localhost:5432/bookwise_db'
    )
    
    # Disable SQLAlchemy event system (saves resources)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
