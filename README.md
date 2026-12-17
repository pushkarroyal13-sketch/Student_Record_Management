# Student Record Management

A Django web application for managing student records.

## Features

- User login and logout
- Add, view, edit, and delete student records
- Student search
- Record fields for roll number, name, age, gender, department, email, phone, and marks
- SQLite database

## Requirements

- Python 3
- Django

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install Django:

```powershell
pip install django
```

3. Apply database migrations:

```powershell
python manage.py migrate
```

4. Start the development server:

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.
