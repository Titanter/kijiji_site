from django.db import models
from django.conf import settings
from django.contrib.postgres.fields import ArrayField
# Create your models here.
# class Room(models.Model):
    # room_id = models.CharField(max_length=20)
    # users = ArrayField(settings.AUTH_USER_MODEL,size = 2)
    
class Room(models.Model):
    room_id = models.CharField(max_length=20, primary_key=True)
    
class PMMessage(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room_id = models.ForeignKey(Room, on_delete=models.CASCADE, default='temp')
    timestamp = models.DateTimeField(auto_now_add=True)
    content = models.TextField(unique=False, blank = False)