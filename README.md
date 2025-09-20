#  BookWise – Personal Reading Tracker

BookWise is a Flask-based web application that helps users track their reading journey.  
You can add books, update their status, write reviews, and manage them with a connected PostgreSQL database.  
The app is fully deployed and hosted on **Render**.  

---

##  Features
- Add new books (Title, Author, Genre, Status).  
- Update book status (`Planned`, `Reading`, `Finished`).  
- Add reviews and ratings for books.  
- Delete books with confirmation.  
- Contact form for user feedback (stored in database).  
- Integrated with **PostgreSQL** for persistent storage.  
- Deployed on **Render** with a cloud-hosted database.  

---

##  Tech Stack
- **Backend:** Flask (Python)  
- **Database:** PostgreSQL with Flask-SQLAlchemy  
- **Frontend:** HTML, CSS, Jinja2 Templates, JavaScript  
- **Deployment:** Render (Web Service + PostgreSQL Database)  

---

##  Installation (Local Setup)

1. **Clone the Repository**
   ```bash
   git clone https://github.com/JESMARIYA-ARUN/BookWise-Personal-Reading-Tracker.git
   cd BookWise-Personal-Reading-Tracker
2. **Create and Activate Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate     # Mac/Linux
   venv\Scripts\activate        # Windows
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
4. **Configure Database**
   ```bash
   Update config.py with your database credentials:
   python
   SQLALCHEMY_DATABASE_URI = 'postgresql://username:password@localhost:5432/bookwise_db'
6. **Initialize Database**
   ```bash
   python
   >>> from app import app, db
   >>> with app.app_context():
   ...     db.create_all()

7. **(Optional) Populate Sample Books**
   ```bash
   python populate_books.py
8.  **Run the App**
   ```bash
   python app.py
   App will be live at: http://127.0.0.1:5000/