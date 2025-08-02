#  BookWise – Personal Reading Tracker

BookWise is a Flask-based web application that helps users log, review, and manage books they are reading, have read, or plan to read. It offers a user-friendly interface, dynamic filtering, status updates, and review functionality.

![BookWise Screenshot](images/demo-screenshot.png)

---

##  Features

-  **Track Your Reading**: Add books with title, author, genre, and status (Planned, Reading, Finished).
-  **Review and Rate**: Submit reviews and rate finished books with a 1–5 star scale.
-  **Search and Filter**: Live search and dropdown filters to browse books easily.
-  **Update Status**: Click a book card to change its reading status using a dynamic form.
-  **Interactive Quotes**: Inspiring book quotes animated on the homepage.
-  **Contact Form**: Reach out via a contact form with validation.
-  **Responsive Design**: Optimized for desktops, tablets, and mobile devices.
-  **OOP Integration**: Uses Python classes for book modeling and review management.
-  **Deployed on Render.com**

---

## 🧱 Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Backend**: Python 3, Flask
- **Templating**: Jinja2
- **Deployment**: Render.com
- **Design**: Responsive layout, semantic HTML, accessible forms

---

## 🗃️ Project Structure
bookwise/
├── app.py
├── models.py
├── requirements.txt
├── render.yaml
├── static/
│ ├── css/
│ │ └── style.css
│ ├── js/
│ │ └── script.js
│ └── images/
├── templates/
│ ├── base.html
│ ├── home.html
│ ├── library.html
│ ├── review.html
│ └── contact.html
└── README.md

---

## ⚙️ Setup Instructions (Local)
**Clone the Repository**
   ```bash
   git clone https://github.com/your-username/bookwise.git
   cd bookwise
# Create virtual environment (Windows)
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# -----------------------------------------
# For macOS/Linux, uncomment the lines below:
# python3 -m venv venv
# source venv/bin/activate
# -----------------------------------------

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
flask run
