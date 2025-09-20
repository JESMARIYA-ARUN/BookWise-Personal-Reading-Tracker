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
        'DATABASE_URL', 'postgresql://bookwise_db_5f3t_user:u01gwZ9BwmESieVK2xxhmGYc2LRsvb7G@dpg-d37b080gjchc73c4ilog-a.frankfurt-postgres.render.com/bookwise_db_5f3t'
    )
    
    # Disable SQLAlchemy event system (saves resources)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
