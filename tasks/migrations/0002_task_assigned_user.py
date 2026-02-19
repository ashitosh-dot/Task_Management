from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('tasks', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='task',
            name='assigned_user',
            field=models.ForeignKey(
                blank=True,
                help_text='User who owns/created this task (FK → auth_user.id)',
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='tasks',
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
