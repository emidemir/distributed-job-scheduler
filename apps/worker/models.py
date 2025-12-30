# ========== DJANGO IMPORTS ==========
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator

# ========== PYTHON IMPORTS ==========
import uuid

class Worker(models.Model):
    id = models.UUIDField(editable=False, primary_key=True, default=uuid.uuid4, unique=True)
    name = models.CharField(max_length=50)
    worker_ip_address = models.GenericIPAddressField() #IPAddressField is depreciated.
    
    class WorkerStatus(models.TextChoices):
        ALIVE="Alive"
        DEAD="Dead"
        BUSY="Busy"
    
    status = models.CharField(choices=WorkerStatus.choices)

class TaskRetry(models.Model):
    id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, primary_key=True)
    attempt_number = models.PositiveSmallIntegerField(default=0, validators=[MaxValueValidator(4)])
    worker_id = models.ForeignKey(Worker, on_delete=models.CASCADE)

    retry_time = models.DateTimeField()
    
    class TaskRetryStatus(models.TextChoices):
        RETRYING = "Retrying"
        FAILED = "Failed"
        SUCCESS = "Success"
    
    status = models.CharField(choices=TaskRetryStatus.choices)