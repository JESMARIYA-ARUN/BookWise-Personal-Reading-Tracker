# ---------------------------------------
# BookWise – Personal Reading Tracker App
# ---------------------------------------

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Secret key required for flashing messages


# ------------------------
# Book Class Definition
# ------------------------

class Book:
    """A class to represent a book and its attributes."""

    def __init__(self, title, author, genre, status, review=None, rating=None):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = status  # Possible values: 'Planned', 'Reading', 'Finished'
        self.review = review
        self.rating = rating if rating is not None else 0

    def to_dict(self):
        """Return book details as a dictionary (useful for templates)."""
        return self.__dict__


# ------------------------
# Sample Book Data
# ------------------------

book_library = [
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


# ------------------------
# Routes
# ------------------------

@app.route('/')
def home():
    """Render the homepage."""
    return render_template('home.html')


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    
    #Handle contact form submission.
    #For POST: capture and print contact form data.
    #For GET: render the contact form.
    
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        subject = request.form.get("subject")
        message = request.form.get("message")

        # Simulate email sending by printing to console
        print(f"Message from {name} <{email}> | Subject: {subject}")
        print(f"{message}")

        flash("Thank you for contacting us! We'll get back to you soon.")
        return redirect("/contact")

    return render_template("contact.html")


@app.route('/library', methods=['GET'])
def library():
    
    #Display the library of books.
    #Supports filtering by reading status.
    
    selected_status = request.args.get('status_filter')

    if selected_status:
        filtered_books = [book.to_dict() for book in book_library if book.status == selected_status]
    else:
        filtered_books = [book.to_dict() for book in book_library]

    return render_template('library.html', books=filtered_books, selected_status=selected_status)


@app.route('/update-status/<title>', methods=['POST'])
def update_status(title):

    #Update the reading status of a book identified by its title.

    new_status = request.form.get('status')

    for book in book_library:
        if book.title == title:
            book.status = new_status
            break

    return redirect(url_for('library'))


@app.route('/book-reviews', methods=['GET', 'POST'])
def book_reviews():

    #Display and handle book review submissions.
    #For POST: update review and rating for a selected book.
    #For GET: show the list of books for review.

    if request.method == 'POST':
        book_title = request.form.get('book_title')
        review = request.form.get('review')
        rating = request.form.get('rating')

        if book_title and review and rating:
            for book in book_library:
                if book.title == book_title:
                    book.review = review
                    book.rating = int(rating)
                    flash(f"Review for '{book_title}' submitted successfully!")
                    break
        else:
            flash("Please fill all the fields!")

        return redirect(url_for('book_reviews'))

    books = [book.to_dict() for book in book_library]
    return render_template('reviews.html', books=books)


@app.route('/add-book', methods=['GET', 'POST'])
def add_book():
    
    #Handle adding a new book to the library.
    #For POST: extract form data and append to book_library.
    #For GET: show the add book form.

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        genre = request.form['genre']
        status = request.form['status']

        new_book = Book(title, author, genre, status)
        book_library.append(new_book)

        flash(f"Book '{title}' added successfully!")
        return redirect(url_for('library'))

    return render_template('add_book.html')


# ------------------------
# Run the Application
# ------------------------

if __name__ == '__main__':
    app.run(debug=True)
