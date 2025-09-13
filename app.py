# app.py
from flask import Flask
from routes import initialize_routes  # Import the function to register routes

# ------------------------
# Initialize Flask app
# ------------------------
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flash messages

# ------------------------
# Register routes from routes.py
# ------------------------
initialize_routes(app)

# ------------------------
# Run the Flask app
# ------------------------
if __name__ == '__main__':
    app.run(debug=True)
