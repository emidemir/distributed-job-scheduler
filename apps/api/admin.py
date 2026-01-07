from django.contrib import admin
from apps.api.models import Task, ExecutionLog

# Register your models here.
admin.site.register(Task)
admin.site.register(ExecutionLog)