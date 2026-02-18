# School Management System

A comprehensive Django web application for managing school operations including student information, academics, teacher management, and fee collection.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Database Setup](#database-setup)
- [User Roles](#user-roles)
- [API Endpoints](#api-endpoints)
- [Contributing](#contributing)
- [License](#license)

## Features

### Core Functionality

- **User Management**
  - Role-based authentication (Admin, Teacher, Student)
  - User registration and login
  - Profile management
  - Password reset functionality
  - Change password functionality

- **Student Management**
  - Student registration and profile management
  - Roll number assignment
  - Class and section assignment
  - Student information tracking

- **Teacher Management**
  - Teacher registration
  - Qualification and experience tracking
  - Teacher assignment to classes/subjects

- **Academic Management**
  - Class and section management
  - Subject creation and management
  - Attendance tracking
  - Exam management
  - Result management

- **Fee Management**
  - Fee structure creation
  - Fee payment tracking
  - Student fee management
  - Payment history

- **Dashboard**
  - Role-specific dashboards
  - Admin dashboard for system overview
  - Teacher dashboard for class management
  - Student dashboard for academic information

## Tech Stack

- **Backend**: Django 5.2.11
- **Database**: SQLite (development), can be configured for PostgreSQL/MySQL
- **Frontend**: HTML5, CSS3
- **Python Version**: 3.8+

## Project Structure

```
school_management_django/
├── accounts/              # User authentication and profiles
│   ├── models.py         # User and Profile models
│   ├── views.py          # Authentication views
│   ├── forms.py          # User forms
│   ├── urls.py           # Authentication routes
│   └── migrations/       # Database migrations
│
├── core/                  # Core school management
│   ├── models.py         # Class, Section, Subject, Student, Teacher models
│   ├── views.py          # Core management views
│   ├── forms.py          # Core forms
│   ├── urls.py           # Core routes
│   └── migrations/       # Database migrations
│
├── academics/            # Academic management
│   ├── models.py         # Attendance, Exam, Result models
│   ├── views.py          # Academic views
│   ├── forms.py          # Academic forms
│   ├── urls.py           # Academic routes
│   └── migrations/       # Database migrations
│
├── fees/                 # Fee management
│   ├── models.py         # Fee structure and payment models
│   ├── views.py          # Fee management views
│   ├── forms.py          # Fee forms
│   ├── urls.py           # Fee routes
│   └── migrations/       # Database migrations
│
├── school_management/    # Project settings
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py          # WSGI configuration
│   └── asgi.py          # ASGI configuration
│
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   ├── login.html       # Login page
│   ├── 403.html         # Forbidden page
│   ├── academics/       # Academic templates
│   ├── accounts/        # Account templates
│   ├── core/            # Core templates
│   ├── dashboards/      # Dashboard templates
│   └── fees/            # Fee templates
│
├── static/              # Static files
│   └── css/
│       └── styles.css   # Custom styles
│
├── db.sqlite3           # SQLite database (development)
├── manage.py            # Django management script
└── README.md            # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd school_management_django
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:

     ```bash
     venv\Scripts\activate
     ```

   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install required packages**

   ```bash
   pip install django==5.2.11
   ```

   Or if a `requirements.txt` exists:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Environment Variables

Create a `.env` file in the project root (optional for development):

```
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Database Configuration

Currently configured for SQLite. To use PostgreSQL or MySQL:

1. Update `DATABASES` in `school_management/settings.py`
2. Install the appropriate driver: `pip install psycopg2` (PostgreSQL) or `pip install mysql-connector-python` (MySQL)

### Static Files

Static files are configured in `school_management/settings.py`:

```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

For production, run:

```bash
python manage.py collectstatic
```

## Running the Application

### Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### Production Deployment

For production deployment, follow Django's deployment checklist:

1. Set `DEBUG = False`
2. Configure `ALLOWED_HOSTS`
3. Use a production database
4. Use a production web server (Gunicorn, uWSGI, etc.)
5. Configure HTTPS/SSL
6. Set appropriate security settings

## Database Setup

### Running Migrations

Apply all database migrations:

```bash
python manage.py migrate
```

### Creating a Superuser

Create an admin account:

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account with email and password.

### Loading Initial Data

If initial data fixtures are available:

```bash
python manage.py loaddata fixture_name
```

## User Roles

The system supports three user roles:

### 1. Admin

- Full system access
- Manage users (students, teachers)
- Manage classes, sections, subjects
- View all system reports
- Access admin dashboard

### 2. Teacher

- Manage attendance
- Enter exam results
- View assigned classes and students
- Access teacher dashboard

### 3. Student

- View personal information
- Check attendance records
- View exam results
- Check fee status
- Access student dashboard

## API Endpoints

### Authentication

- `POST /accounts/login/` - User login
- `POST /accounts/logout/` - User logout
- `POST /accounts/register/` - User registration
- `POST /accounts/change-password/` - Change password
- `POST /accounts/forgot-password/` - Request password reset
- `GET /accounts/profile/` - View user profile
- `POST /accounts/profile/update/` - Update profile

### Core Management

- `GET /core/students/` - List all students
- `POST /core/students/create/` - Create student
- `GET /core/teachers/` - List all teachers
- `POST /core/teachers/create/` - Create teacher
- `GET /core/classes/` - List all classes
- `POST /core/classes/create/` - Create class
- `GET /core/sections/` - List all sections
- `POST /core/sections/create/` - Create section
- `GET /core/subjects/` - List all subjects
- `POST /core/subjects/create/` - Create subject

### Academics

- `GET /academics/attendance/` - View attendance records
- `POST /academics/attendance/create/` - Mark attendance
- `GET /academics/exams/` - List exams
- `POST /academics/exams/create/` - Create exam
- `GET /academics/results/` - View results
- `POST /academics/results/create/` - Enter results

### Fees

- `GET /fees/dashboard/` - Fee dashboard
- `GET /fees/structure/` - Fee structure list
- `POST /fees/structure/create/` - Create fee structure
- `GET /fees/student-fees/` - Student fee information
- `POST /fees/payment/` - Record payment

### Dashboards

- `GET /dashboards/admin/` - Admin dashboard
- `GET /dashboards/teacher/` - Teacher dashboard
- `GET /dashboards/student/` - Student dashboard

## Contributing

1. Fork the repository
2. Create a new branch for your feature (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError: No module named 'django'`

- **Solution**: Activate your virtual environment and run `pip install django==5.2.11`

**Issue**: Database migration errors

- **Solution**: Run `python manage.py migrate --run-syncdb`

**Issue**: Static files not loading

- **Solution**: Run `python manage.py collectstatic --noinput` in production

**Issue**: Permission denied errors

- **Solution**: Check file permissions and ensure proper user has access

## Support

For issues and questions, please open an issue in the repository or contact the development team.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Last Updated**: February 2026
**Version**: 1.0.0
**Status**: In Development
