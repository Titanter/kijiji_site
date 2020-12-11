from django.db import models
from django.conf import settings
# Create your models here.
class PMChatRoom(models.Model):
    room_id = models.AutoField(primary_key=True)
    
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, help_text="users connected")

class PMMessage(models.Model):
    #user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    
    #room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE)
        
    sent = models.DateTimeField(auto_now_add=True)
    
    content = models.TextField(unique=False,blank=False)
    
    