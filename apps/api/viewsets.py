# ========== DJANGO IMPORTS ==========
from django.contrib.auth import get_user_model
from django.http import Http404

# ========== DRF IMPORTS ==========
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

# ========== PROJECT IMPORTS ==========
from apps.api.serializers import TaskSerializer
from apps.api.models import Task
from apps.api.permissions import IsOwner

User = get_user_model()

# I was curious if IsOwner permission is applied to delete operation, because I don't want a user to be able to delete
# objects other then his/her own.
# https://www.django-rest-framework.org/api-guide/permissions/#overview-of-access-restriction-methods
# In this link, check the second bulletpoint. It says "Object level permissions can only be applied to retrieve, modify and deletion actions."
# I guess we're safe??
class TaskViewset(ModelViewSet):
    serializer_class = TaskSerializer
    user_lookup_kwarg = 'owner'
    # permission_classes=[IsOwner]

    def get_queryset(self):
        user_tasks = Task.objects.filter(**{self.user_lookup_kwarg:self.request.user.id}) # The '.id' at the end made me spent 30 minutes!!!!!!!!! I was getting object instance instead of id for lookup
        return user_tasks.exclude(status = str(Task.Status.PROCESSING))
    
    # Only for development purposes
    def perform_create(self, serializer):
        serializer.save(**{self.user_lookup_kwarg:self.request.user}, status=Task.Status.RECEIVED)
    
    def update(self, request, *args, **kwargs):
        # Update logic will first check the Task status. Actions will be taken accordingly
        instance = self.get_object()
        if instance.status in ["Received", "Pending", "Queued", "Success", "Fail"]:
            return super().update(request, *args, **kwargs)
        elif instance.status in ["Processing"]:
            return Response({"message":"Task is currently running, please try later!"}, status=status.HTTP_403_FORBIDDEN)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.status in ["Received", "Pending", "Queued", "Success", "Fail"]:
            return super().destroy(request, *args, **kwargs)
        elif instance.status in ["Processing"]:
            return Response({"message":"Task is currently running, please try later!"}, status=status.HTTP_403_FORBIDDEN)


    # # Only left this as a reminder for how to customize the creation process.
    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(request.data)
    #     serializer.is_valid(raise_exception=True)
    #     serializer.save(owner = request.user)
    #     return Response({'message':'Created a new task!'}, status=status.HTTP_201_CREATED)
