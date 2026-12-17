# Student Record Management System

## 1. Project Overview

Student Record Management is a full-stack Django web application for storing and managing student information.

The application provides a staff login system and allows authorized users to:

- View all student records.
- Search students by name or roll number.
- Add a new student.
- Edit an existing student.
- Delete a student after confirmation.
- View summary statistics on the dashboard.
- Access Django's built-in administration panel.

The project uses:

- **Backend:** Django 6.1.4
- **Database:** SQLite
- **Frontend:** Django templates, HTML, CSS, and JavaScript
- **Authentication:** Django user authentication

## 2. Features

### Authentication

- Staff members must log in before viewing student records.
- The login form uses Django authentication.
- Only active staff or superuser accounts can sign in.
- Logged-in users can log out from the navigation menu.

### Dashboard

The dashboard displays:

- Total number of matching or displayed students.
- Total number of students in the database.
- Number of unique departments.
- Average marks.
- A list of recently added students.
- Links for adding, editing, and deleting records.

### Student Search

Search results are matched against:

- Student name.
- Roll number.

The search is case-insensitive.

### Student Management

Each student record contains:

| Field | Description | Validation |
|---|---|---|
| Roll Number | Unique student identifier | Required and unique |
| Student Name | Full student name | Required |
| Age | Student age | Required; must be positive |
| Gender | Male, Female, or Other | Required |
| Department | Academic department | Required |
| Email | Student email address | Valid email format required |
| Phone | Student phone number | Maximum 15 characters |
| Marks | Student marks | Number from 0 to 100 |

## 3. Project Structure

```text
Student_Record_Management/
|-- manage.py
|-- db.sqlite3
|-- student_management/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|   `-- asgi.py
|-- students/
|   |-- admin.py
|   |-- apps.py
|   |-- forms.py
|   |-- models.py
|   |-- tests.py
|   |-- urls.py
|   |-- views.py
|   `-- migrations/
|-- templates/
|   |-- base.html
|   |-- registration/
|   `-- students/
|-- static/
|   |-- css/
|   `-- js/
`-- README.md
```

### Important Files

- `manage.py`: Runs Django commands such as migrations, tests, and the development server.
- `student_management/settings.py`: Stores project settings, database configuration, templates, and static files.
- `student_management/urls.py`: Connects the project URL paths to the installed applications.
- `students/models.py`: Defines the `Student` database model.
- `students/forms.py`: Defines the form used to create and edit student records.
- `students/views.py`: Contains authentication and student-management logic.
- `students/urls.py`: Defines login, dashboard, add, edit, and delete routes.
- `templates/`: Contains HTML templates.
- `static/`: Contains CSS and JavaScript files.
- `db.sqlite3`: The SQLite database file.

## 4. System Requirements

- Windows 10 or Windows 11
- Python 3.13 or a compatible Python version
- Django 6.1.4
- PowerShell
- A modern web browser

## 5. Installation

### Step 1: Open the Project Folder

Open PowerShell and change to the project directory:

```powershell
cd "C:\Users\katak\OneDrive\Documents\Desktop\Student_Record_Management"
```

### Step 2: Create a Virtual Environment

Create an isolated Python environment for this project:

```powershell
python -m venv venv
```

If `python` is not recognized, use the Python launcher:

```powershell
py -m venv venv
```

### Step 3: Activate the Virtual Environment

Activate the environment in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

After activation, the terminal prompt should begin with `(venv)`.

If PowerShell blocks activation, allow scripts only for the current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Django

Install Django inside the active virtual environment:

```powershell
python -m pip install django
```

### Step 5: Apply Database Migrations

Migrations create the required database tables:

```powershell
python manage.py migrate
```

To confirm that Django found no migration problems:

```powershell
python manage.py makemigrations --check
```

### Step 6: Create an Admin Account

Create a staff account that can log in to the application:

```powershell
python manage.py createsuperuser
```

Enter:

1. A username.
2. An email address.
3. A password.
4. The password again for confirmation.

The new account must be both active and staff-enabled. A Django superuser has these properties.

## 6. Running the Application

Start the Django development server:

```powershell
python manage.py runserver
```

Open the application in a browser:

- Student application: http://127.0.0.1:8000/
- Django admin panel: http://127.0.0.1:8000/admin/

Stop the server by pressing `Ctrl+C` in the terminal.

To make the server available on the local network:

```powershell
python manage.py runserver 0.0.0.0:8000
```

## 7. Application Routes

| URL | Purpose |
|---|---|
| `/login/` | Log in using a staff account |
| `/logout/` | Log out of the application |
| `/` | View and search student records |
| `/add/` | Add a student |
| `/edit/<student_id>/` | Edit a student |
| `/delete/<student_id>/` | Confirm and delete a student |
| `/admin/` | Open Django administration |

## 8. Using the Application

### Log In

1. Open http://127.0.0.1:8000/login/.
2. Enter the superuser or staff username.
3. Enter the password.
4. Select the login button.

Only active staff accounts can access the student pages.

### View Students

After login, the dashboard displays:

- Student records.
- Total student count.
- Department count.
- Average marks.
- Recent students.

### Search Students

1. Enter a name or roll number in the search field.
2. Submit the search.
3. Matching records are displayed.
4. Clear the search field to view all records.

### Add a Student

1. Select **Add Student**.
2. Enter all required fields.
3. Enter marks between `0` and `100`.
4. Submit the form.
5. Use a unique roll number for each student.

### Edit a Student

1. Find the record on the dashboard.
2. Select the edit action.
3. Change the required fields.
4. Submit the form to save the changes.

### Delete a Student

1. Find the record on the dashboard.
2. Select the delete action.
3. Review the confirmation page.
4. Confirm the deletion.

Deleting a student is permanent.

## 9. Database Model

The `Student` model is defined in `students/models.py`.

```python
class Student(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    student_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    department = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
```

## 10. Running Tests

Run the complete test suite:

```powershell
python manage.py test
```

Run tests only for the `students` application:

```powershell
python manage.py test students
```

The tests cover student search, adding, editing, deleting, login protection, and dashboard navigation.

## 11. Django Development Commands

```powershell
# Open Django shell
python manage.py shell

# Create migration files after model changes
python manage.py makemigrations

# Apply migration files
python manage.py migrate

# Start Django server
python manage.py runserver

# Create a staff/superuser account
python manage.py createsuperuser

# Run application tests
python manage.py test

# Check project configuration
python manage.py check
```

## 12. Git and GitHub

Create or update a commit from the project folder:

```powershell
git add .
git commit -m "Update Student Record Management"
git push origin main
```

To add or change the GitHub remote:

```powershell
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/Student_Record_Management.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with the GitHub account username.

## 13. Troubleshooting

### Python is not recognized

Use the Python launcher:

```powershell
py manage.py runserver
```

Or add Python to the Windows `PATH`, then reopen PowerShell.

### Django is not recognized or installed

Activate the virtual environment, then install Django:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install django
```

### A migration error occurs

Run the migration commands again:

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Port 8000 is already in use

Run the server on another port:

```powershell
python manage.py runserver 8001
```

Then open http://127.0.0.1:8001/.

### Login page opens but credentials fail

Create a new staff account:

```powershell
python manage.py createsuperuser
```

### Database table errors occur

Stop the server and apply migrations:

```powershell
python manage.py migrate
python manage.py check
```

## 14. Development Notes

- `DEBUG` is enabled for local development.
- `ALLOWED_HOSTS` is empty for local development.
- SQLite is stored in `db.sqlite3`.
- Do not commit real secret keys or production credentials.
- Before production deployment:
  - Set `DEBUG = False`.
  - Configure `ALLOWED_HOSTS`.
  - Replace the Django `SECRET_KEY`.
  - Use a production database and web server.
  - Configure environment variables for sensitive values.
