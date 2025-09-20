# populate_books.py
# -----------------------------
# Script to populate the PostgreSQL database with sample books
# Run this once to insert initial book data
# -----------------------------

from app import app
from models import db, Book

# Sample books data
sample_books = [
    {"title": "The Alchemist", "author": "Paulo Coelho", "genre": "Fiction", "status": "Finished", "review": "Inspirational read!", "rating": 5},
    {"title": "1984", "author": "George Orwell", "genre": "Dystopian", "status": "Reading", "review": "", "rating": 4},
    {"title": "Atomic Habits", "author": "James Clear", "genre": "Self-help", "status": "Planned"},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "genre": "Classic", "status": "Finished", "review": "A timeless masterpiece.", "rating": 5},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "genre": "Classic", "status": "Reading"},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "Non-fiction", "status": "Finished", "review": "Eye-opening history!", "rating": 5},
    {"title": "Educated", "author": "Tara Westover", "genre": "Memoir", "status": "Planned"},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "genre": "Classic", "status": "Reading", "review": "", "rating": 3},
    {"title": "Becoming", "author": "Michelle Obama", "genre": "Memoir", "status": "Finished", "review": "Very inspiring!", "rating": 5},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "Fantasy", "status": "Finished", "review": "Magical journey!", "rating": 4},
    {"title": "Meditations", "author": "Marcus Aurelius", "genre": "Philosophy", "status": "Planned"},
    {"title": "The Power of Habit", "author": "Charles Duhigg", "genre": "Self-help", "status": "Reading"},
    {"title": "Brave New World", "author": "Aldous Huxley", "genre": "Dystopian", "status": "Finished", "review": "A bit chilling.", "rating": 4}
]

# Use Flask app context to access the database
with app.app_context():
    for book_data in sample_books:
        # Check if the book already exists to avoid duplicates
        existing_book = Book.query.filter_by(title=book_data["title"]).first()
        if not existing_book:
            book = Book(
                title=book_data["title"],
                author=book_data["author"],
                genre=book_data["genre"],
                status=book_data["status"],
                review=book_data.get("review"),
                rating=book_data.get("rating")
            )
            db.session.add(book)
    db.session.commit()
    print("Sample books have been added to the database!")
