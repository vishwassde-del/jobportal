from django.db import models

# Create your models here.
class Homeitems(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=200)

    def __str__(self):
        return self.name
    
class LoginModel(models.Model):
    name=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class SignupModel(models.Model):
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