# check_messages.py
from models import db, ContactMessage
from app import app

# Use the Flask app context
with app.app_context():
    # Fetch all contact messages
    messages = ContactMessage.query.all()

    if not messages:
        print("No messages found in the database.")
    else:
        print(f"Found {len(messages)} messages:\n")
        for msg in messages:
            print(f"ID: {msg.id}")
            print(f"Name: {msg.name}")
            print(f"Email: {msg.email}")
            print(f"Subject: {msg.subject}")
            print(f"Message: {msg.message}")
            print("-" * 30)
