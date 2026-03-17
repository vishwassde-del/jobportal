from django.db import models

#one to one relationship
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    department = models.CharField(max_length=100)
    bio=models.TextField()
    phone = models.PositiveBigIntegerField()
    dob=models.DateField()
    profile_pic=models.ImageField(upload_to='profiles/')

    def __str__(self):
        return self.user.name
    
#one to many relationship
class Catagory(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Products(models.Model):
    catagory_id=models.ForeignKey(Catagory,on_delete=models.CASCADE,related_name='products')
    product_name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    product_image=models.ImageField(upload_to='products/')

    def __str__(self):
        return self.product_name
#many to many relationship

class Course(models.Model):
    name=models.CharField(max_length=100)
    duration=models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Student(models.Model):
    courses=models.ManyToManyField(Course,related_name='students')
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name