from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
# Create your models here.
class PMChatRoom(models.Model):
    room_id = models.AutoField(primary_key=True)
    
class PMChatUsers(models.Model):
    room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE, default =1)
    
    users = models.ForeignKey(User, on_delete = models.CASCADE, default =1)

class PMMessage(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, default =1)
    
    room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE, default =1)
        
    sent = models.DateTimeField(auto_now_add=True)
    
    content = models.TextField(unique=False,blank=False)