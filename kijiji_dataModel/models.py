from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.contrib.auth.models import User
from django.conf import settings
# Create your models here.
class kijiji_user(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20,null=True)
    account_balance = models.DecimalField(decimal_places=2,max_digits=3,null=True)
    item_list = ArrayField(models.CharField(max_length=25),size=20,null=True)
    

class Item(models.Model):
    owner = models.CharField(max_length=20)
    #images = models.
    price = models.DecimalField(decimal_places=2,max_digits=3)
    description = models.TextField()
    #comment_list = ArrayField(models.CharField(max_length=25),size=20)
    
class Comment(models.Model):
    text = models.TextField()
    author = models.CharField(max_length=20)
    date = models.DateField()
class Blog(models.Model):
    #entries
    date = models.DateField()
    mod_date = models.DateField()
    
class Entry(models.Model):
    author = models.CharField(max_length=20)
    date = models.DateField()