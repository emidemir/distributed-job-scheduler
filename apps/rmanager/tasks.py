from apps.api.models import Task
from celery import shared_task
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
        task.status = "Processing"
        task.save()
        # Get values for the functions
        parameters = list(task.task_parameters.values())
        
        if task.task == "Sleep":
            print("Entering sleep function")
            sleep.delay(parameters[0])
        if task.task == "Print Message":
            print_message.delay(parameters[0])    
        if task.task == "Add":
            add.delay(parameters[0], parameters[1])
            
@shared_task
def sleep(duration):
    for i in range(duration):
        print(f"Sleeping ..{i}..")
        time.sleep(i)

@shared_task
def add(x, y):
    sum = x + y
    print(f"{x} + {y} = {sum}")
    return sum

@shared_task
def print_message(message):
    print(message)