# ========== DJANGO IMPORTS ==========
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# ========== PYTHON IMPORTS ==========
import uuid

# ========== APP IMPORTS ==========


class Task(models.Model):
    uuid = models.UUIDField(primary_key=True, unique=True, null=False, blank=False, editable=False, default=uuid.uuid4)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Status(models.TextChoices):
        RECEIVED = "Received"
        PENDING = "Pending"
        QUEUED = "Queued"
        PROCESSING = "Processing"
        SUCCESS = "Success"
        FAIL = "Fail"
    
    status = models.CharField(choices=Status.choices, max_length=10, default=Status.RECEIVED)

    class TaskType(models.TextChoices):
        SLEEP = 'Sleep'
        PRINT_MESSAGE = 'Print Message'
        ADD = 'Add'
    
    task = models.CharField(max_length=20, choices=TaskType.choices, default=TaskType.SLEEP)    # Function name 

    task_parameters = models.JSONField()                            # Function parameters
    task_description = models.TextField()                           # IDK, just saw this online
    return_value = models.JSONField(null=True)                               # Store the worker result

class ExecutionLog(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, null=False, blank=False)
    # https://stackoverflow.com/a/50666323/17799171
    task_id = models.OneToOneField(Task, on_delete=models.CASCADE, related_name="log")

    start_time = models.TimeField(null=True)
    end_time = models.TimeField(null=True)

    class ExecutionStatus(models.TextChoices):
        PENDING="Pending"
        RUNNING="Running"
        FAILED="Failed"
        SUCCESS="Success"
    
    status = models.CharField(choices=ExecutionStatus.choices)
