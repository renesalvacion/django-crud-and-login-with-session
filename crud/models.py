from django.db import models

# Create your models here.

class Account(models.Model):
    fullname = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=300)

    def __str__(self):
        return self.username
    
class User(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    status = models.CharField(max_length=100, default="Active")

    def __str__(self):
        return self.fullname
    
