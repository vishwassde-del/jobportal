from django.db import models

# Create your models here.
class user(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()

    def __str__(self):
        return self.name
    
class UserData(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField()
    password=models.CharField(max_length=100)

    def __str__(self):
        return self.username
    
class Mobile(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name
    