# Task Management System

A comprehensive Django-based task management application with features for creating, updating, deleting, and tracking tasks with history functionality.

## Features

- ✅ **Task Management**: Create, read, update, and delete tasks
- 📊 **Dashboard**: View task statistics and status overview
- 🗂️ **Task History**: Track deleted tasks with restore functionality
- 🎨 **Modern UI**: Responsive Bootstrap 5 design
- 📱 **Mobile Friendly**: Works seamlessly on all devices
- 🔔 **Status Tracking**: Multiple status options (Pending, In Progress, Completed, On Hold)
- ⏰ **Deadline Management**: Set and track task deadlines
- 🔍 **Search & Filter**: Easily find and organize tasks
- 💾 **Bulk Operations**: Delete all or restore all tasks at once

## Technology Stack

- **Backend**: Django 5.0.1
- **Database**: SQLite (default), easily configurable for PostgreSQL/MySQL
- **Frontend**: Bootstrap 5, Font Awesome icons
- **Python**: 3.8+

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- virtualenv (recommended)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd task_project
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

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Apply database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (for admin access)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create your admin account.

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
task_project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore file
├── README.md                # Project documentation
│
├── task_project/            # Main project directory
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── tasks/                   # Tasks application
│   ├── __init__.py
│   ├── admin.py             # Admin interface configuration
│   ├── apps.py              # App configuration
│   ├── models.py            # Database models (Task, TaskHistory)
│   ├── views.py             # View functions
│   ├── urls.py              # App URL patterns
│   ├── forms.py             # Form definitions
│   ├── tests.py             # Unit tests
│   └── migrations/          # Database migrations
│
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   └── tasks/
│       ├── task_list.html   # Task list view
│       ├── task_form.html   # Task creation/edit form
│       └── task_history.html # Task history view
│
└── static/                  # Static files (CSS, JS, images)
```

## Usage Guide

### Creating a Task

1. Click on "New Task" in the navigation bar or on the home page
2. Fill in the required fields:
   - Assignee Name
   - Task Title
   - Description
   - Status (Pending, In Progress, Completed, On Hold)
   - Deadline
3. Click "Create Task"

### Updating a Task

1. From the task list, click the edit (pencil) icon next to the task
2. Modify the fields as needed
3. Click "Update Task"

### Deleting Tasks

- **Single Task**: Click the delete (trash) icon next to the task
- **All Tasks**: Click "Delete All" button on the task list page
- Deleted tasks are moved to the History section

### Restoring Tasks

1. Navigate to the "History" page
2. Find the task you want to restore
3. Click the restore (undo) icon
4. The task will be moved back to the active task list

### Viewing History

- Click "History" in the navigation bar
- View all deleted tasks
- Options to restore or permanently delete tasks

## API Endpoints

- `/` - Task list (home page)
- `/create/` - Create new task
- `/update/<id>/` - Update task
- `/delete/<id>/` - Delete task
- `/delete-all/` - Delete all tasks
- `/history/` - View task history
- `/restore/<id>/` - Restore task from history
- `/restore-all/` - Restore all tasks
- `/history/delete/<id>/` - Permanently delete from history
- `/history/delete-all/` - Clear all history

## Running Tests

Run the test suite:
```bash
python manage.py test tasks
```

## Admin Interface

Access the Django admin panel at `/admin/` to:
- Manage tasks and history
- View detailed task information
- Perform administrative operations
- Access user management

## Customization

### Changing the Database

Edit `task_project/settings.py` and modify the `DATABASES` configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Adding More Status Options

Edit `tasks/models.py` and modify the `STATUS_CHOICES`:

```python
STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('completed', 'Completed'),
    ('on_hold', 'On Hold'),
    ('your_status', 'Your Custom Status'),  # Add here
]
```

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up a production database (PostgreSQL recommended)
4. Configure static files with WhiteNoise or a CDN
5. Use a production server (Gunicorn, uWSGI)
6. Set up HTTPS
7. Configure environment variables for secrets

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions, please open an issue on the project repository.

## Screenshots

### Task List
- View all active tasks with statistics
- Quick access to create, edit, and delete functions

### Task Creation/Edit
- Clean, intuitive form interface
- Validation and error handling

### Task History
- Track all deleted tasks
- Restore or permanently delete options

## Changelog

### Version 1.0.0
- Initial release
- Complete task CRUD functionality
- Task history and restore features
- Bootstrap 5 responsive design
- Admin interface integration
- Unit tests included

## Future Enhancements

- User authentication and authorization
- Task assignment to specific users
- Task categories and tags
- Email notifications for deadlines
- File attachments
- Advanced search and filtering
- Calendar view
- Task priority levels
- Recurring tasks
- API endpoints for mobile apps

---

Made with ❤️ using Django
