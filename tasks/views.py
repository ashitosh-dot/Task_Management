from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import Task, TaskHistory
from .forms import TaskForm


@login_required
def task_list(request):
    """Display all active tasks."""
    tasks = Task.objects.all()
    context = {
        'tasks': tasks,
        'total_tasks': tasks.count(),
        'pending_tasks': tasks.filter(status='pending').count(),
        'completed_tasks': tasks.filter(status='completed').count(),
    }
    return render(request, 'tasks/task_list.html', context)


def task_create(request):
    """Create a new task."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            if request.user.is_authenticated:
                task.assigned_user = request.user
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('task_list')
    else:
        form = TaskForm()
    
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create'})


def task_update(request, pk):
    """Update an existing task."""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'action': 'Update',
        'task': task
    })


def task_delete(request, pk):
    """Delete a task and move it to history."""
    task = get_object_or_404(Task, pk=pk)
    
    # Create history entry before deleting
    TaskHistory.objects.create(
        name=task.name,
        title=task.title,
        description=task.description,
        status=task.status,
        deadline=task.deadline
    )
    
    task.delete()
    messages.success(request, 'Task deleted and moved to history!')
    return redirect('task_list')


def task_delete_all(request):
    """Delete all tasks and move them to history."""
    if request.method == 'POST':
        tasks = Task.objects.all()
        
        # Bulk create history entries
        with transaction.atomic():
            history_entries = [
                TaskHistory(
                    name=task.name,
                    title=task.title,
                    description=task.description,
                    status=task.status,
                    deadline=task.deadline
                )
                for task in tasks
            ]
            TaskHistory.objects.bulk_create(history_entries)
            tasks.delete()
        
        messages.success(request, 'All tasks deleted and moved to history!')
    
    return redirect('task_list')


def task_history(request):
    """Display task history (deleted tasks)."""
    history = TaskHistory.objects.all()
    return render(request, 'tasks/task_history.html', {
        'history': history,
        'total_deleted': history.count()
    })


def task_restore(request, pk):
    """Restore a task from history."""
    history_item = get_object_or_404(TaskHistory, pk=pk)
    
    # Create new task from history
    Task.objects.create(
        name=history_item.name,
        title=history_item.title,
        description=history_item.description,
        status=history_item.status,
        deadline=history_item.deadline
    )
    
    history_item.delete()
    messages.success(request, 'Task restored successfully!')
    return redirect('task_list')


def task_restore_all(request):
    """Restore all tasks from history."""
    if request.method == 'POST':
        history_items = TaskHistory.objects.all()
        
        with transaction.atomic():
            tasks = [
                Task(
                    name=item.name,
                    title=item.title,
                    description=item.description,
                    status=item.status,
                    deadline=item.deadline
                )
                for item in history_items
            ]
            Task.objects.bulk_create(tasks)
            history_items.delete()
        
        messages.success(request, 'All tasks restored successfully!')
    
    return redirect('task_history')


def history_delete(request, pk):
    """Permanently delete a task from history."""
    history_item = get_object_or_404(TaskHistory, pk=pk)
    history_item.delete()
    messages.warning(request, 'Task permanently deleted from history!')
    return redirect('task_history')


def history_delete_all(request):
    """Permanently delete all tasks from history."""
    if request.method == 'POST':
        TaskHistory.objects.all().delete()
        messages.warning(request, 'All history cleared permanently!')
    
    return redirect('task_history')
