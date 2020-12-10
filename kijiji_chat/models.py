from django.db import models
from django.conf import settings
from kijiji_dataModel import models as dm
# Create your models here.
class Room(models.Model):
    room_id = models.CharField(max_length=20, primary_key=True)
    user = models.ManyToManyField(dm.User)
    
class PMMessage(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room_id = models.ForeignKey(Room, on_delete=models.CASCADE, default='temp')
    timestamp = models.DateTimeField(auto_now_add=True)
    content = models.TextField(unique=False, blank = False)
    
    class Meta:
        ordering = ['timestamp']