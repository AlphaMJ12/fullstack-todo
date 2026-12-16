from django.db import models
from django.contrib.auth.models import User  # <-- Add this import

class Task(models.Model):
    # Add this line: Link each task to a User. If a user is deleted, delete their tasks too.
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True) 
    
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title