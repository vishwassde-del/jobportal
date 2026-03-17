from django.shortcuts import render
from facebook.models import Employee,Student,Product
import random
import smtplib
from email.mime.text import MIMEText
from django.http import HttpResponse

def email_logic(request):
    otp = random.randint(1000, 9999)
    sender = 'vishwasvishwas918@gmail.com'
    receiver = 'vishwas.sde@gmail.com'
    password = 'jbzv ztap tfhl jbbs'

    subject = 'Your verification code is here'
    body = f'Your OTP code is: {otp}'
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        server.quit()
        return HttpResponse('Email sent successfully ')
    except Exception as e:
        return HttpResponse('Failed to send email')
    
def display(request):
    data=Employee.objects.all()
    data2=Student.objects.all()
    prod=Product.objects.all()
    return render(request, './facebook/index.html', {'data': data,"data2":data2,"prod":prod})
def product_display(request):
    prod=Product.objects.all()
    return render(request, './facebook/product.html', {"prod":prod})