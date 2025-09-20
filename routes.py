# routes.py
# -----------------------------
# Flask route definitions with PostgreSQL integration
# -----------------------------

from flask import render_template, request, redirect, url_for, flash
from models import db, Book ,ContactMessage  
from sqlalchemy import func 

# Register all routes with the Flask app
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
        # Get filter value from query parameters (?status_filter=Reading)
        status_filter = request.args.get("status_filter")

        # Apply filter if provided, otherwise return all books from database
        if status_filter:
            books = Book.query.filter_by(status=status_filter).all()
        else:
            books = Book.query.all()

        # Render the library page, passing books and filter value
        return render_template('library.html', books=books, selected_status=status_filter)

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
            # Check if book already exists
            existing_book = Book.query.filter(
                func.lower(Book.title) == title.lower(),
                func.lower(Book.author) == author.lower()
            ).first()

            if existing_book:
                flash(f"Book '{title}' already exists!")
                return redirect(url_for('add_book'))

            # Create a new Book object and save it to the database
            new_book = Book(title=title, author=author, genre=genre, status=status)
            try:
                db.session.add(new_book)
                db.session.commit()
                #flash(f"Book '{title}' added successfully!")
            except Exception as e:
                db.session.rollback()
                flash("Error adding book. Please try again.")
                print("DB Error:", e)
            return redirect(url_for('library'))

        # Render add book form for GET request
        return render_template("add_book.html")

    # -----------------------------
    # Update Status Route
    # -----------------------------
    @app.route('/update-status/<int:book_id>', methods=['POST'])
    def update_status(book_id):
        book = Book.query.get(book_id)
        if book:
            new_status = request.form.get('status')
            book.update_status(new_status)
            db.session.commit()  # Save the new status to the database
        return redirect(url_for("library"))

    # -----------------------------
    # Book Reviews Route
    # -----------------------------
    @app.route('/book-reviews', methods=['GET', 'POST'])
    def book_reviews():
        if request.method == "POST":
            book_id = request.form.get("book_title")
            review = request.form.get("review")
            rating = request.form.get("rating")

            if book_id and review and rating:
                book = Book.query.get(int(book_id))
                if book:
                    book.add_review(review, int(rating))
                    db.session.commit()  # Save review and rating permanently
                    flash(f"Review for '{book.title}' submitted successfully!")
            else:
                flash("Please fill all the fields!")

            return redirect(url_for('book_reviews'))

        # For GET request: get all books from database
        books = Book.query.all()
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

            # Save message to database
            new_message = ContactMessage(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            db.session.add(new_message)
            db.session.commit()

            # Flash a confirmation message
            flash(f"Thank you {name}, your message has been received!")

            return redirect(url_for("contact"))

        # Render contact form
        return render_template("contact.html")
    # -----------------------------
    # Delete Book Route
    # -----------------------------
    @app.route('/delete-book/<int:book_id>', methods=['POST'])
    def delete_book(book_id):
    #Delete a book from the database
        book = Book.query.get(book_id)
        if book:
            db.session.delete(book)
            db.session.commit()
        else:
            flash("Book not found.")
        return redirect(url_for('library'))

