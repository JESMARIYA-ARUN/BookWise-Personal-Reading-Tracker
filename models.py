# models.py
class Book:
    def __init__(self, title, author, genre, status, review=None, rating=None):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status 
        self.review = review
        self.rating = rating if rating is not None else 0

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "status": self.status,
            "review": self.review,
            "rating": self.rating,
        }

    # Update the book's reading status
    def update_status(self, new_status):
        self.status = new_status

    # Add reviews
    def add_review(self, review, rating):
            self.review = review
            self.rating = rating

    # Class method to add a new book into a library list
    def add_book(cls, library, title, author, genre, status):
        #Creates a new Book object and adds it to the library list
        new_book = cls(title, author, genre, status)
        library.append(new_book)
        return new_book

