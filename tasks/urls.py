from django.urls import path
from . import views

urlpatterns = [
    # Task management URLs
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('update/<int:pk>/', views.task_update, name='task_update'),
    path('delete/<int:pk>/', views.task_delete, name='task_delete'),
    path('delete-all/', views.task_delete_all, name='task_delete_all'),
    
    # History URLs
    path('history/', views.task_history, name='task_history'),
    path('restore/<int:pk>/', views.task_restore, name='task_restore'),
    path('restore-all/', views.task_restore_all, name='task_restore_all'),
    path('history/delete/<int:pk>/', views.history_delete, name='history_delete'),
    path('history/delete-all/', views.history_delete_all, name='history_delete_all'),
]
