from django.db import models

# Create your models here.
class Employee(models.Model):
    name =models.CharField(max_length=100)
    email =models.EmailField(unique=True)
    address =models.TextField(help_text="Enter the employee's address")
    phone=models.BigIntegerField()
    salary=models.DecimalField(max_digits=10, decimal_places=2)
    date_of_joining=models.DateTimeField(auto_now_add=True)

    def __str__(self):
       return self.name
    

class Student(models.Model):
    name =models.CharField(max_length=100)
    email =models.EmailField(unique=True)
    address =models.TextField(help_text="Enter the student's address")
    phone=models.BigIntegerField()
    roll_number=models.CharField(max_length=20, unique=True)
    date_of_admission=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    city=models.CharField(max_length=50)

    def __str__(self):
       return self.name
class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    supplier=models.CharField(max_length=100)
    varient=models.CharField(max_length=100)
    processor=models.CharField(max_length=100)
    battery=models.CharField(max_length=100)
    camera=models.TextField()

    def __str__(self):
       return self.name