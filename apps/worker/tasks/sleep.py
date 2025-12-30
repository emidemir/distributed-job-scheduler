from celery import shared_task
import time
import os

@shared_task
def sleep(x:int):
    """Sleeps for the given duration"""
    temp = 0
    while(temp <= x):
        print(f"Process {os.getpid()} is sleeping...")
        time.sleep(1)
    return None