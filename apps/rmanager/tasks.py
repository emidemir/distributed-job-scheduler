from apps.api.models import Task
from celery import shared_task

@shared_task
def fifo_scheduler():
    print("----------FIFO SCHEDULE ENTERED----------\n")
    # Change status of Received objects as Pending
    # Bulk update: https://stackoverflow.com/a/12661327/17799171
    # received_tasks = Task.objects.filter(status = "Received").update(status = 'Pending').save()

    # pending_tasks = Task.objects.filter(status = "Pending").order_by('created_at').save()
    
    print("----------pending tasks ordered----------\n")