from django.db import models
from django.contrib.auth.models import User

class AudioFile(models.Model):
    audio = models.FileField(upload_to="uploads/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.file_name} ({self.upload_time})"
