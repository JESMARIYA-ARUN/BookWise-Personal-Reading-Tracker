# app.py
# -----------------------------
# Main application entry point
# -----------------------------

from flask import Flask
from models import db
from routes import initialize_routes
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# Initialize SQLAlchemy database
db.init_app(app)

# Create tables if they don't exist
with app.app_context():
    db.create_all()

# Register all routes with the app
initialize_routes(app)

if __name__ == '__main__':
    app.run(debug=True)

