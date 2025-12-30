# ========== DJANGO IMPORTS ==========
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator

# ========== PYTHON IMPORTS ==========
import uuid

# ========== APP IMPORTS ==========
from apps.worker.models import Worker
from apps.api.models import Task

# Create your models here.
class ResourceAllocation(models.Model):
    id = models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, unique=True)
    worker_id = models.ForeignKey(Worker, on_delete=models.CASCADE)
    task_id = models.ForeignKey(Task, on_delete=models.CASCADE)

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

class JobSchedule(models.Model):
    execution_time = models.DateTimeField()
    task_id = models.ForeignKey(Task, on_delete=models.CASCADE)

    class TaskScheduleStatus(models.TextChoices):
        IN_QUEUE = "In queue"
        ASSIGNED = "Assigned"
        REJECTED = "Rejected"

    status = models.CharField(TaskScheduleStatus.choices)