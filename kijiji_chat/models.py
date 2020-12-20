from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
# Create your models here.
#Table to hold the room id
class PMChatRoom(models.Model):
    room_id = models.AutoField(primary_key=True)
#Table to contain the two in the chat
class PMChatUsers(models.Model):
    room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE, default =1)
    
    sen = models.ForeignKey(User, on_delete = models.CASCADE, default =1, related_name='sender')
    
    rec = models.ForeignKey(User, on_delete = models.CASCADE, default =1, related_name='receiver')
#Table containing the info from the sender and the receiver
class PMMessage(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, default =1)
    
    name = models.CharField(max_length=20, default='uknown')
    
    room = models.ForeignKey(PMChatRoom, on_delete=models.CASCADE, default =1)
        
    sent = models.DateTimeField(auto_now_add=True)
    
    content = models.TextField(unique=False,blank=False)