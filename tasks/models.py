from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User


class Task(models.Model):
    """Model representing a task in the system."""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
    ]

    # Foreign Key linking Task → User (from App11 / auth system)
    # This is the PK-FK relationship: User.id (PK) ← Task.assigned_user (FK)
    assigned_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks',
        help_text="User who owns/created this task (FK → auth_user.id)"
    )
    
    name = models.CharField(max_length=100, help_text="Task assignee name")
    title = models.CharField(max_length=200, help_text="Task title")
    description = models.TextField(max_length=1000, help_text="Detailed task description")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        help_text="Current status of the task"
    )
    created_at = models.DateTimeField(auto_now_add=True, help_text="Task creation timestamp")
    updated_at = models.DateTimeField(auto_now=True, help_text="Last update timestamp")
    deadline = models.DateTimeField(help_text="Task deadline")
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
    
    def __str__(self):
        return f"{self.title} - {self.name}"
    
    def is_overdue(self):
        """Check if the task is overdue."""
        return timezone.now() > self.deadline and self.status != 'completed'
    
    def save(self, *args, **kwargs):
        """Override save to update the updated_at field."""
        super().save(*args, **kwargs)


class TaskHistory(models.Model):
    """Model to store deleted tasks for history/restore functionality."""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
    ]
    
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=1000)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    deleted_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField()
    
    class Meta:
        ordering = ['-deleted_at']
        verbose_name = 'Task History'
        verbose_name_plural = 'Task Histories'
    
    def __str__(self):
        return f"[Deleted] {self.title} - {self.name}"
