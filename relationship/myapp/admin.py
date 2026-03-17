from django.contrib import admin
from .models import User, UserProfile, Products, Catagory, Course, Student
# Register your models here.
admin.site.register(User)
admin.site.register(UserProfile)
admin.site.register(Catagory)
admin.site.register(Products)
admin.site.register(Course)
admin.site.register(Student)