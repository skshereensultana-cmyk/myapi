from django.db import models
from django.contrib.auth.models import User # Import Django's built-in User model

class Post(models.Model):
    owner = models.ForeignKey(
        User,
        related_name='posts',
        on_delete=models.CASCADE
    ) # Link to User

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} by {self.owner.username}"