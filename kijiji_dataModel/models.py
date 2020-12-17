from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.conf import settings
# Create your models here.
class User(models.Model):
    #user_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    user_id = models.AutoField(primary_key=True)
    
    first_name = models.CharField(max_length=20)
    
    last_name = models.CharField(max_length=40)
    
    date_of_birth = models.DateField()
    
    status = models.CharField(max_length=20)
    
    password = models.CharField(max_length=20)
    
    email = models.CharField(max_length=40)
    
    account_balance = models.DecimalField(decimal_places=2,max_digits=3)
    
    item_list = ArrayField(models.CharField(max_length=25),size=20)
    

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