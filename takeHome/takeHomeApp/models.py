from django.db import models
from django.db import models
from django.contrib.auth.models import User
# Create your models here.

from django.db import models

class TestModel(models.Model):
    name = models.CharField(max_length=100)


#Model for Task
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title