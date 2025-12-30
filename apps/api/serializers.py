# ========== DJANGO IMPORTS ==========

# ========== DRF IMPORTS ==========
from rest_framework import serializers

# ========== PROJECT IMPORTS ==========
from apps.api.models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['uuid', 'owner', 'created_at', 'status', 'task', 'task_parameters', 'task_description']
        read_only_fields = ('uuid', 'owner', 'status')
        # validators = []
    
    # # Wrote this to remind myself how do serializer methods work
    # def validate_created_at(self):
    # def validate(self, data):
    # def create(self, validated_data):