from django.contrib import admin
from .models import Employee,Student,User,Product
# Register your models here.

admin.site.register(Employee)
admin.site.register(Student)
admin.site.register(User)
admin.site.register(Product)