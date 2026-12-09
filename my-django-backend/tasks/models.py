from django.db import models

class Task(models.Model):
    # This creates a column for the task title
    title = models.CharField(max_length=200)
    # This creates a True/False column, defaulting to False
    completed = models.BooleanField(default=False)
    # This automatically saves the date and time the task was created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This tells the admin panel how to display the task name
        return self.title