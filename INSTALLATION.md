# Installation Guide

This guide will walk you through setting up the Task Management System on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
- **pip**: Usually comes with Python
- **Git** (optional): For cloning the repository

## Quick Start (Automated Setup)

### On Linux/macOS:
```bash
chmod +x setup.sh
./setup.sh
```

### On Windows:
```cmd
setup.bat
```

The automated setup will:
- Create a virtual environment
- Install all dependencies
- Run database migrations
- Set up static files

## Manual Installation

### Step 1: Navigate to Project Directory
```bash
cd task_project
```

### Step 2: Create Virtual Environment

**On Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables (Optional)

Create a `.env` file from the template:
```bash
cp .env.example .env
```

Edit `.env` and update the values:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Step 5: Database Setup

Run migrations to create the database:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser

Create an admin account:
```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- Username
- Email (optional)
- Password (enter twice)

### Step 7: Collect Static Files
```bash
python manage.py collectstatic
```

### Step 8: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at:
- **Main App**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Post-Installation

### Access the Application

1. **Main Application**
   - Open your browser
   - Navigate to http://127.0.0.1:8000/
   - Start creating tasks!

2. **Admin Panel**
   - Navigate to http://127.0.0.1:8000/admin/
   - Log in with your superuser credentials
   - Manage tasks, users, and view detailed information

### Verify Installation

Run the test suite to ensure everything is working:
```bash
python manage.py test tasks
```

All tests should pass.

## Troubleshooting

### Issue: "Command not found: python"

**Solution**: Use `python3` instead of `python`:
```bash
python3 manage.py runserver
```

### Issue: "No module named 'django'"

**Solution**: Ensure virtual environment is activated:
```bash
# Linux/macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Then reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Migration errors

**Solution**: Delete the database and migrations:
```bash
# Delete database
rm db.sqlite3

# Delete migration files (except __init__.py)
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# Recreate migrations
python manage.py makemigrations
python manage.py migrate
```

### Issue: Port already in use

**Solution**: Use a different port:
```bash
python manage.py runserver 8080
```

Then access at http://127.0.0.1:8080/

### Issue: Static files not loading

**Solution**: Run collectstatic:
```bash
python manage.py collectstatic --clear --noinput
```

## Database Configuration

### Using SQLite (Default)

No additional configuration needed. Database file: `db.sqlite3`

### Using PostgreSQL

1. Install PostgreSQL and create a database:
```sql
CREATE DATABASE task_db;
CREATE USER task_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE task_db TO task_user;
```

2. Install PostgreSQL adapter:
```bash
pip install psycopg2-binary
```

3. Update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'task_db',
        'USER': 'task_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

4. Run migrations:
```bash
python manage.py migrate
```

### Using MySQL

1. Install MySQL and create a database:
```sql
CREATE DATABASE task_db CHARACTER SET utf8mb4;
CREATE USER 'task_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON task_db.* TO 'task_user'@'localhost';
FLUSH PRIVILEGES;
```

2. Install MySQL adapter:
```bash
pip install mysqlclient
```

3. Update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'task_db',
        'USER': 'task_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

4. Run migrations:
```bash
python manage.py migrate
```

## Production Deployment

### Preparation

1. **Update settings.py**:
```python
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
SECRET_KEY = 'your-production-secret-key'
```

2. **Install production server**:
```bash
pip install gunicorn
```

3. **Collect static files**:
```bash
python manage.py collectstatic
```

### Using Gunicorn

```bash
gunicorn task_project.wsgi:application --bind 0.0.0.0:8000
```

### Using Nginx (Recommended)

1. Install Nginx
2. Configure Nginx:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /path/to/task_project;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

3. Restart Nginx:
```bash
sudo systemctl restart nginx
```

### Using Docker (Optional)

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput
RUN python manage.py migrate

EXPOSE 8000

CMD ["gunicorn", "task_project.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Build and run:
```bash
docker build -t task-management .
docker run -p 8000:8000 task-management
```

## Environment Variables

Create a `.env` file with:

```env
# Required
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com

# Database (if using PostgreSQL)
DATABASE_NAME=task_db
DATABASE_USER=task_user
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432

# Email (optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

Load in settings.py:
```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=lambda v: [s.strip() for s in v.split(',')])
```

## System Requirements

### Minimum Requirements
- Python 3.8+
- 512 MB RAM
- 100 MB disk space
- Any modern browser

### Recommended Requirements
- Python 3.10+
- 1 GB RAM
- 500 MB disk space
- Chrome, Firefox, Safari, or Edge (latest versions)

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## Getting Help

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review Django logs in the console
3. Check browser console for JavaScript errors
4. Open an issue on the project repository

---

Happy task managing! 🚀
