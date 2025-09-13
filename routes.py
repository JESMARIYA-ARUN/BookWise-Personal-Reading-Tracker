# routes.py
# -----------------------------
# This file contains all the Flask route definitions.
# Keeping routes in a separate module improves maintainability
# and separates business logic from the application setup (app.py).

from flask import render_template, request, redirect, url_for, flash
from models import Book

# ------------------------
# Sample Book Data
# ------------------------

books = [
    Book("The Alchemist", "Paulo Coelho", "Fiction", "Finished", "Inspirational read!", 5),
    Book("1984", "George Orwell", "Dystopian", "Reading", "", 4),
    Book("Atomic Habits", "James Clear", "Self-help", "Planned"),
    Book("To Kill a Mockingbird", "Harper Lee", "Classic", "Finished", "A timeless masterpiece.", 5),
    Book("The Great Gatsby", "F. Scott Fitzgerald", "Classic", "Reading"),
    Book("Sapiens", "Yuval Noah Harari", "Non-fiction", "Finished", "Eye-opening history!", 5),
    Book("Educated", "Tara Westover", "Memoir", "Planned"),
    Book("The Catcher in the Rye", "J.D. Salinger", "Classic", "Reading", "", 3),
    Book("Becoming", "Michelle Obama", "Memoir", "Finished", "Very inspiring!", 5),
    Book("The Hobbit", "J.R.R. Tolkien", "Fantasy", "Finished", "Magical journey!", 4),
    Book("Meditations", "Marcus Aurelius", "Philosophy", "Planned"),
    Book("The Power of Habit", "Charles Duhigg", "Self-help", "Reading"),
    Book("Brave New World", "Aldous Huxley", "Dystopian", "Finished", "A bit chilling.", 4)
]

#Register all routes with the Flask app
def initialize_routes(app):
    
    # -----------------------------
    # Home Page Route
    # -----------------------------
    @app.route('/')
    def home():
        # Renders the homepage template
        return render_template("home.html")

    # -----------------------------
    # Library Page Route
    # -----------------------------
    @app.route('/library', methods=['GET'])
    def library():
        global books  # Access the main Book objects list
        # Get filter value from query parameters (?status_filter=Reading)
        selected_status = request.args.get("status_filter")

        # Apply filter if provided, otherwise return all books
        if selected_status:
            filtered_books = [book.to_dict() for book in books if book.status == selected_status]
        else:
            filtered_books = [book.to_dict() for book in books]

        # Render the library page, passing books and filter value
        return render_template("library.html", books=filtered_books, selected_status=selected_status)

    # -----------------------------
    # Add Book Route
    # -----------------------------
    @app.route('/add-book', methods=['GET', 'POST'])
    def add_book():
        if request.method == "POST":
            # Extract form data
            title = request.form["title"]
            author = request.form["author"]
            genre = request.form["genre"]
            status = request.form["status"]

        # Use the Book class method to add book
            Book.add_book(books, title, author, genre, status)
            flash(f"Book '{title}' added successfully!")
            return redirect(url_for('library'))

        # Render add_book form if GET request
        return render_template("add_book.html")

    # -----------------------------
    # Update Status Route
    # -----------------------------
    @app.route('/update-status/<title>', methods=['POST'])
    def update_status(title):
        new_status = request.form.get('status')
        # Find the book by title
        for book in books:
            if book.title == title:
                book.update_status(new_status)
                flash(f"Status for '{title}' updated to {new_status}.")
                break

        # Redirect back to library
        return redirect(url_for("library"))

    # -----------------------------
    # Book Reviews Route
    # -----------------------------
    @app.route('/book-reviews', methods=['GET', 'POST'])
    def book_reviews():
        global books  # Use the main list of Book objects

        if request.method == "POST":
            title = request.form.get("book_title")
            review = request.form.get("review")
            rating = request.form.get("rating")

            # Update the selected book with review and rating
            if title and review and rating:
                for book in books:
                    if book.title == title:
                        book.add_review(review, int(rating))
                        flash(f"Review for '{title}' submitted successfully!")
                        break
            else:
                flash("Please fill all the fields!")

            # Redirect to avoid form resubmission
            return redirect(url_for('book_reviews'))

        # For GET request: pass Book objects directly to template
        return render_template("reviews.html", books=books)


    # -----------------------------
    # Contact Page Route
    # -----------------------------
    @app.route('/contact', methods=['GET', 'POST'])
    def contact():
        if request.method == "POST":
            name = request.form["name"]
            email = request.form["email"]
            subject = request.form["subject"]
            message = request.form["message"]

            # Flash a confirmation message
            flash(f"Thank you {name}, your message has been received!")
            return redirect(url_for("contact"))

        # Render contact form
        return render_template("contact.html")
