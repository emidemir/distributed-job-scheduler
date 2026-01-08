from apps.api.models import Task, ExecutionLog
from celery import shared_task
from django.utils import timezone
import time
import json

@shared_task
def scheduler():
    # Change status of Received objects as Pending
    # https://docs.djangoproject.com/en/6.0/ref/models/querysets/#django.db.models.query.QuerySet.update:~:text=The%20update()%20method%20returns%20the%20number%20of%20affected%20rows%3A
    # Update returns int.
    Task.objects.filter(status = "Received").update(status = 'Pending')
    pending_tasks = Task.objects.filter(status="Pending")

    for task in pending_tasks:
        task.status = "Queued"
        task.save()
        
        if task.task == "Sleep":
            print("Entering sleep function")
            sleep.delay(task.uuid)
        if task.task == "Print Message":
            print_message.delay(task.uuid)    
        if task.task == "Add":
            add.delay(task.uuid)

@shared_task
def sleep(task_id):
    start_time = timezone.now()
    task = Task.objects.get(uuid=task_id)

    # https://stackoverflow.com/a/50666323/17799171
    task.log.start_time = start_time
    task.log.status = "Running"
    task.log.save()
    
    task.save()
    
    try:
        task.status = "Processing"
        task.save()
        # Get values for the functions
        parameters = list(task.task_parameters.values())
        for i in range(parameters[0]):
            print(f"Sleeping ..{i}..")
            time.sleep(1)
    except: 
        task.status = "Fail"
        task.log.status = "Failed"
        task.log.save()
        task.save()


    end_time = timezone.now()
    task.log.end_time = end_time
    task.log.status = "Success"
    task.log.save()

    task.status = "Success"
    task.save()

@shared_task
def add(task_id):
    start_time = timezone.now()
    task = Task.objects.get(uuid=task_id)
    
    # https://stackoverflow.com/a/50666323/17799171
    task.log.start_time = start_time
    task.log.status = "Running"
    task.log.save()

    task.save()

    try:
        task.status = "Processing"
        task.save()
        # Get values for the functions
        parameters = list(task.task_parameters.values())
        sum = parameters[0] + parameters[1]
        print(f"{parameters[0]} + {parameters[1]} = {sum}")
        return sum
    except:
        task.status = "Fail"
        task.log.status = "Failed"
        task.log.save()
        task.save()
    
    end_time = timezone.now()
    task.log.end_time = end_time
    task.log.status = "Success"
    task.log.save()

    task.status = "Success"
    task.save()
    
@shared_task
def print_message(task_id):
    start_time = timezone.now()

    task = Task.objects.get(uuid=task_id)

    # https://stackoverflow.com/a/50666323/17799171
    task.log.start_time = start_time
    task.log.status = "Running"
    task.log.save()

    task.save()
    
    try:
        task.status = "Processing"
        task.save()
        # Get values for the functions
        parameters = list(task.task_parameters.values())
        print(parameters[0])
    except:
        task.status = "Fail"
        task.log.status = "Failed"
        task.log.save()
        task.save()
    end_time = timezone.now()
    task.log.end_time = end_time
    task.log.status = "Success"
    task.log.save()
    task.status = "Success"
    task.save()
