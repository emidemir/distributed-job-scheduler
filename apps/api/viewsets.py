# ========== DJANGO IMPORTS ==========
from django.contrib.auth import get_user_model
from django.http import Http404

# ========== DRF IMPORTS ==========
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.reverse import reverse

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
        return user_tasks
    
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

    # Another 30 minutes went into this: I was initially trying to return response from the perform create method and it didn't work for some reason. I moved the logic below into
    # this create method and it worked. I'll look into it immediately and write down the reason.
    # https://medium.com/@lakshminp/drf-object-creation-methods-60476bb9783e
    # This medium blog says create is responsible for returning a request but I dunno man, it's weird.
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(**{self.user_lookup_kwarg:self.request.user}, status=Task.Status.RECEIVED)
        
        # https://www.django-rest-framework.org/api-guide/routers/#:~:text=Action-,URL%20Name,-%7Bprefix%7D/
        return Response({
            "instance": serializer.data,
            "message":"Task request received. You can poll the task status in the given url. Result will be returned when the task is done.",
            "url": reverse("taskapi:task-detail", kwargs={"pk": instance.uuid}, request=self.request)
        }, status=status.HTTP_201_CREATED)
    
    def retrieve(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance)
            
            if instance.status == "Success":
                return Response({
                    "message": "Task succesfully processed!",
                    "Task": serializer.data
                }, status = status.HTTP_200_OK)
            elif  instance.status == "Fail":
                return Response({
                    "message": "Task failed!",
                    "Task": serializer.data
                }, status=status.HTTP_400_BAD_REQUEST)
            else:
                return Response({
                    "message": f"Task status: {instance.status}"
                }, status=status.HTTP_200_OK)
        except Task.DoesNotExist:
            return Response({
                "message": "Task with the given id does not exists!"
            }, status=status.HTTP_400_BAD_REQUEST)

    # # Only left this as a reminder for how to customize the creation process.
    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(request.data)
    #     serializer.is_valid(raise_exception=True)
    #     serializer.save(owner = request.user)
    #     return Response({'message':'Created a new task!'}, status=status.HTTP_201_CREATED)
