# Event Management System (Django)

A simple Event Management System built using Django.  
This project demonstrates CRUD operations, Django Forms, static & media configuration, and template inheritance.

---

## Features

- Add Event (with image upload)
- View All Events (Home Page)
- View Event Details
- Edit Event
- Delete Event (with confirmation)
- Poster image upload (Media handling)
- Static CSS styling
- Template inheritance using base.html
- Responsive modern UI

---

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite (Default Django Database)

---

## How to Run the Project

Follow the steps below to run this project locally:

### 1. Clone the Repository

git clone <your-repository-link>  
cd eventsite

---

### 2. Create a Virtual Environment (Recommended)

python -m venv venv

Activate the virtual environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

---

### 3. Install Required Packages

pip install django  
pip install pillow

---

### 4. Apply Database Migrations

python manage.py makemigrations  
python manage.py migrate

---

### 5. Run the Development Server

python manage.py runserver

Open your browser and go to:

http://127.0.0.1:8000/

---

The project should now be running successfully.
