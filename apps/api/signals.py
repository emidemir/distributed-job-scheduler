# https://www.geeksforgeeks.org/python/how-to-create-and-use-signals-in-django/
# ========== DJANGO IMPORTS ==========
from django.db.models.signals import post_save
from django.dispatch import receiver

# ========== PROJECT IMPORTS ==========
from apps.api.models import Task, ExecutionLog

@receiver(post_save, sender = Task)
def create_execution_log_object(sender, instance, created, **kwargs):
    if created:
        ExecutionLog.objects.create(status = "Pending", task_id = instance)