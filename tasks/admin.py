from django.contrib import admin
from .models import Task, TaskHistory


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin interface for Task model."""
    list_display = ['title', 'name', 'status', 'deadline', 'created_at', 'updated_at']
    list_filter = ['status', 'created_at', 'deadline']
    search_fields = ['title', 'name', 'description']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    
    fieldsets = (
        ('Task Information', {
            'fields': ('name', 'title', 'description')
        }),
        ('Status & Deadline', {
            'fields': ('status', 'deadline')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']


@admin.register(TaskHistory)
class TaskHistoryAdmin(admin.ModelAdmin):
    """Admin interface for TaskHistory model."""
    list_display = ['title', 'name', 'status', 'deleted_at', 'deadline']
    list_filter = ['status', 'deleted_at']
    search_fields = ['title', 'name', 'description']
    date_hierarchy = 'deleted_at'
    ordering = ['-deleted_at']
    
    readonly_fields = ['deleted_at']
