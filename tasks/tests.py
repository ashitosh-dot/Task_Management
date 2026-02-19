from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .models import Task, TaskHistory


class TaskModelTest(TestCase):
    """Test cases for Task model."""
    
    def setUp(self):
        """Set up test data."""
        self.task = Task.objects.create(
            name='John Doe',
            title='Test Task',
            description='This is a test task',
            status='pending',
            deadline=timezone.now() + timedelta(days=7)
        )
    
    def test_task_creation(self):
        """Test task is created correctly."""
        self.assertEqual(self.task.name, 'John Doe')
        self.assertEqual(self.task.title, 'Test Task')
        self.assertEqual(self.task.status, 'pending')
    
    def test_task_str_method(self):
        """Test task string representation."""
        self.assertEqual(str(self.task), 'Test Task - John Doe')
    
    def test_is_overdue(self):
        """Test overdue detection."""
        # Task with future deadline should not be overdue
        self.assertFalse(self.task.is_overdue())
        
        # Task with past deadline should be overdue
        self.task.deadline = timezone.now() - timedelta(days=1)
        self.task.save()
        self.assertTrue(self.task.is_overdue())


class TaskViewTest(TestCase):
    """Test cases for Task views."""
    
    def setUp(self):
        """Set up test client and data."""
        self.client = Client()
        self.task = Task.objects.create(
            name='Jane Doe',
            title='View Test Task',
            description='Testing views',
            status='in_progress',
            deadline=timezone.now() + timedelta(days=5)
        )
    
    def test_task_list_view(self):
        """Test task list view."""
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'View Test Task')
    
    def test_task_create_view_get(self):
        """Test task create view GET request."""
        response = self.client.get(reverse('task_create'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create')
    
    def test_task_update_view(self):
        """Test task update view."""
        response = self.client.get(reverse('task_update', args=[self.task.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'View Test Task')
    
    def test_task_delete_view(self):
        """Test task delete and move to history."""
        response = self.client.get(reverse('task_delete', args=[self.task.pk]))
        self.assertEqual(response.status_code, 302)  # Redirect
        
        # Check task is deleted
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())
        
        # Check task is in history
        self.assertTrue(TaskHistory.objects.filter(title='View Test Task').exists())


class TaskHistoryModelTest(TestCase):
    """Test cases for TaskHistory model."""
    
    def setUp(self):
        """Set up test data."""
        self.history = TaskHistory.objects.create(
            name='Alice Smith',
            title='Deleted Task',
            description='This task was deleted',
            status='completed',
            deadline=timezone.now() + timedelta(days=3)
        )
    
    def test_history_creation(self):
        """Test history is created correctly."""
        self.assertEqual(self.history.name, 'Alice Smith')
        self.assertEqual(self.history.title, 'Deleted Task')
    
    def test_history_str_method(self):
        """Test history string representation."""
        self.assertEqual(str(self.history), '[Deleted] Deleted Task - Alice Smith')
