from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extended user profile linked to Django's built-in User model.
    Primary Key: id (auto)
    Foreign Key relationship: UserProfile.user -> User (OneToOne)
    Tasks are linked back to User via Task.assigned_user FK.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        primary_key=False,  # id is the PK; user is a unique FK
        help_text="Reference to Django's built-in User"
    )
    phone = models.CharField(max_length=15, blank=True, null=True)
    bio = models.TextField(max_length=300, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'

    def __str__(self):
        return f"Profile of {self.user.username}"
