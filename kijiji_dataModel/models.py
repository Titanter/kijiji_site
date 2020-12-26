from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your models here.
from django.contrib.auth.models import User
import os

def get_image_path(instance, filename):
    return os.path.join('photos', str(instance.id), filename)
    
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    status = models.CharField(max_length=20,null=True)
    account_balance = models.DecimalField(decimal_places=2,max_digits=3,null=True)
    item_list = ArrayField(models.CharField(max_length=25),size=20,null=True)
    profile_image = models.ImageField(upload_to = 'staticfiles/profile_picture', blank=True, null=True)

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

   
class Item(models.Model):
    title = models.CharField(max_length=20, default = "")
    owner = models.CharField(max_length=20, default = "")
    #images = models.
    price = models.DecimalField(decimal_places=2,max_digits=6, default = 0)
    description = models.TextField(default = "")
    #comment_list = ArrayField(models.CharField(max_length=25),size=20)
    liked = models.BooleanField(default = False)
    bought = models.BooleanField(default = False)
    
class Comment(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, default = 0)
    text = models.TextField(default = "")
    author = models.CharField(max_length=20, default = "")
    date = models.DateField()
    
#what do these do?
class Blog(models.Model):
    #entries
    date = models.DateField()
    mod_date = models.DateField()
    
class Entry(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, default = 0)
    author = models.CharField(max_length=20, default = "")
    date = models.DateField()