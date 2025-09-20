# models.py
# -----------------------------
# SQLAlchemy models for the BookWise app
# -----------------------------
from flask_sqlalchemy import SQLAlchemy

# Initialize SQLAlchemy
db = SQLAlchemy()

class Book(db.Model):
    __tablename__ = 'books'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False, unique=True)
    author = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), nullable=False)  # Planned, Reading, Finished
    review = db.Column(db.Text, nullable=True)
    rating = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f"<Book {self.title}>"

    # Convert book object to dictionary (useful for templates)
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'genre': self.genre,
            'status': self.status,
            'review': self.review,
            'rating': self.rating or 0
        }

    # Update book's reading status
    def update_status(self, new_status):
        self.status = new_status

    # Add or update review and rating
    def add_review(self, review_text, rating_value):
        self.review = review_text
        self.rating = rating_value

    # Class method: add a new book to the database
    @classmethod
    def add_book(cls, title, author, genre, status):
        new_book = cls(title=title, author=author, genre=genre, status=status)
        db.session.add(new_book)
        db.session.commit()
        return new_book

    # Class method: remove a book from the database
    @classmethod
    def remove_book(cls, book_id):
        book = cls.query.get(book_id)
        if book:
            db.session.delete(book)
            db.session.commit()
            return True
        return False

    # Class method: get all books or filter by status
    @classmethod
    def get_books(cls, status=None):
        if status:
            return cls.query.filter_by(status=status).all()
        return cls.query.all()

class ContactMessage(db.Model):
    __tablename__ = 'contact_messages'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)

    def __repr__(self):
        return f"<ContactMessage from {self.name}>"

