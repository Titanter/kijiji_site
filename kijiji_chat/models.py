from django.db import models
from django.conf import settings
from kijiji_dataModel.models import User
# Create your models here.
class PMChatRoom(models.Model):
    room_id = models.AutoField(primary_key=True)
    
    users = models.ManyToManyField(User, help_text="users connected")

class PMMessage(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    
    room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE, default =1)
        
    sent = models.DateTimeField(auto_now_add=True)
    
    content = models.TextField(unique=False,blank=False)