# Quick Start Guide - Task Management System

## 🚀 Get Started in 5 Minutes

### Option 1: Automated Setup (Recommended)

#### Linux/macOS
```bash
cd task_project
chmod +x setup.sh
./setup.sh
python manage.py createsuperuser
python manage.py runserver
```

#### Windows
```cmd
cd task_project
setup.bat
python manage.py createsuperuser
python manage.py runserver
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Create admin user
python manage.py createsuperuser

# 6. Start server
python manage.py runserver
```

---

## 🌐 Access Points

After starting the server:

| Service | URL | Description |
|---------|-----|-------------|
| **Main App** | http://127.0.0.1:8000/ | Task management interface |
| **Admin Panel** | http://127.0.0.1:8000/admin/ | Django admin interface |

---

## ⚡ Essential Commands

### Development

```bash
# Start development server
python manage.py runserver

# Start on different port
python manage.py runserver 8080

# Create admin user
python manage.py createsuperuser

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Django shell
python manage.py shell
```

### Database

```bash
# View database schema
python manage.py dbshell

# Flush database (delete all data)
python manage.py flush

# Load data from fixture
python manage.py loaddata fixture.json

# Dump data to fixture
python manage.py dumpdata tasks > fixture.json
```

---

## 📝 Common Tasks

### Creating Your First Task

1. **Navigate to home page**: http://127.0.0.1:8000/
2. **Click "New Task"** button
3. **Fill in the form**:
   - Name: Your name
   - Title: Task title
   - Description: What needs to be done
   - Status: Select status
   - Deadline: Set date and time
4. **Click "Create Task"**
5. **View your task** in the list

### Updating a Task

1. **Find task** in the list
2. **Click edit (pencil) icon**
3. **Modify fields**
4. **Click "Update Task"**

### Deleting a Task

1. **Find task** in the list
2. **Click delete (trash) icon**
3. **Confirm deletion**
4. **Task moves to history**

### Restoring a Deleted Task

1. **Go to History** page
2. **Find the task**
3. **Click restore (undo) icon**
4. **Task returns to main list**

---

## 🎯 Key Features

### Status Options
- 🕐 **Pending**: Not started yet
- 🔄 **In Progress**: Currently working on it
- ✅ **Completed**: Task finished
- ⏸️ **On Hold**: Temporarily paused

### Bulk Operations
- **Delete All**: Remove all tasks at once
- **Restore All**: Recover all deleted tasks
- **Clear History**: Permanently delete history

---

## 🔧 Configuration

### Change Time Zone

Edit `task_project/settings.py`:
```python
TIME_ZONE = 'Your/Timezone'  # e.g., 'America/New_York'
```

### Change Database

Edit `task_project/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Add More Status Options

Edit `tasks/models.py`:
```python
STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('completed', 'Completed'),
    ('on_hold', 'On Hold'),
    ('your_new_status', 'Your New Status'),  # Add here
]
```

Then run:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 🐛 Troubleshooting

### Server won't start
```bash
# Check if port is already in use
# Try different port
python manage.py runserver 8080
```

### Can't import Django
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

### Database errors
```bash
# Delete database and migrations
rm db.sqlite3
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete

# Recreate database
python manage.py makemigrations
python manage.py migrate
```

### Static files not loading
```bash
# Collect static files
python manage.py collectstatic --clear
```

---

## 📚 File Locations

### Important Files
```
task_project/
├── manage.py                   # Main management script
├── db.sqlite3                  # Database (created after migrate)
├── task_project/
│   └── settings.py            # Configuration
└── tasks/
    ├── models.py              # Database models
    ├── views.py               # Business logic
    ├── urls.py                # URL routing
    └── forms.py               # Form definitions
```

### Templates
```
templates/
├── base.html                  # Base layout
└── tasks/
    ├── task_list.html        # Home page
    ├── task_form.html        # Create/Edit form
    └── task_history.html     # History page
```

---

## 💡 Tips & Tricks

### Keyboard Shortcuts in Admin
- `Ctrl+S` / `Cmd+S` - Save
- `Esc` - Close modals

### Django Shell Tricks
```python
# Access models in shell
python manage.py shell

# Import models
from tasks.models import Task, TaskHistory

# View all tasks
Task.objects.all()

# Count tasks
Task.objects.count()

# Filter tasks
Task.objects.filter(status='pending')

# Create task
Task.objects.create(
    name='John',
    title='Test Task',
    description='Testing',
    status='pending',
    deadline='2024-12-31 23:59:59'
)
```

### Reset Everything
```bash
# Complete reset (careful!)
rm db.sqlite3
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

---

## 📊 API Endpoints Quick Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Task list |
| GET/POST | `/create/` | Create task |
| GET/POST | `/update/<id>/` | Update task |
| GET | `/delete/<id>/` | Delete task |
| POST | `/delete-all/` | Delete all |
| GET | `/history/` | View history |
| GET | `/restore/<id>/` | Restore task |
| POST | `/restore-all/` | Restore all |
| GET | `/history/delete/<id>/` | Delete permanently |
| POST | `/history/delete-all/` | Clear history |

---

## 🎨 Customization Quick Tips

### Change Colors

Edit `templates/base.html` CSS:
```css
:root {
    --primary-color: #4a90e2;     /* Main blue */
    --secondary-color: #50c878;   /* Green */
    --danger-color: #e74c3c;      /* Red */
}
```

### Add Custom Field

1. Edit `tasks/models.py` - Add field
2. Edit `tasks/forms.py` - Add to form
3. Edit templates - Display field
4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 🔒 Security Checklist

Before going to production:

- [ ] Set `DEBUG = False`
- [ ] Change `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up HTTPS
- [ ] Use environment variables
- [ ] Configure production database
- [ ] Set up backup system
- [ ] Enable logging
- [ ] Configure CORS (if needed)
- [ ] Set up monitoring

---

## 🎓 Learning Resources

- [Django Docs](https://docs.djangoproject.com/) - Official documentation
- [Bootstrap Docs](https://getbootstrap.com/docs/) - UI framework
- [Python Docs](https://docs.python.org/) - Python reference

---

## 📞 Getting Help

### Documentation Files
- `README.md` - Project overview
- `INSTALLATION.md` - Setup guide
- `PROJECT_OVERVIEW.md` - Complete details
- `FILE_LIST.md` - All files explained

### Common Issues
Check the troubleshooting section in `INSTALLATION.md`

---

## ✅ Verification Steps

After setup, verify everything works:

```bash
# 1. Run tests
python manage.py test

# 2. Check admin
# Visit http://127.0.0.1:8000/admin/
# Login with superuser credentials

# 3. Create a task
# Visit http://127.0.0.1:8000/
# Click "New Task" and create one

# 4. Test delete and restore
# Delete a task
# Go to History
# Restore the task

# All working? You're ready! 🎉
```

---

## 🚀 Next Steps

1. **Explore the Admin Panel**
   - Login at `/admin/`
   - View tasks and history
   - Try bulk operations

2. **Customize the App**
   - Change colors/styling
   - Add your own features
   - Modify status options

3. **Deploy to Production**
   - Follow deployment guide
   - Set up hosting
   - Configure domain

---

**Happy Task Managing! 🎯**

---

*For detailed information, see README.md and INSTALLATION.md*
