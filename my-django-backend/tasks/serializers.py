from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'completed', 'created_at', 'user']  # Include 'user'
        read_only_fields = ['user']  # React cannot set this manually; Django sets it automatically