from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import UserData
from django.contrib.auth.hashers import make_password,check_password

def signup(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('userpassword')
        hashed_password=make_password(password)
        UserData.objects.create(name=username,password=hashed_password)
        return redirect('login')
    else:
        return render(request,'./facebook/signup.html')
    
def login(request):#login from session authentication
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=UserData.objects.filter(name=username).first()
        if user and check_password(password,user.password):
            request.session['user_id']=user.id
            request.session['name']=user.name
            return redirect('home')
        else:
            return redirect('login')
    else:
        return render(request,'./facebook/login.html')

def home(request):
    user = request.session.get('name')

    if not user:
        return redirect('login')
    return render(request,'./facebook/home.html',{'user':user})

# def login(request):
#     if request.method=='POST':
#         username=request.POST.get('username')
#         password=request.POST.get('password')

#         user=UserData.objects.filter(name=username).first()
#         if username==user.name and check_password(password,user.password):
#             return redirect('home')
#         else:
#             return HttpResponse("Login Failed")
#     else:
#         return render(request,'./facebook/login.html')
    
    
# def set_session(request):
#     request.session['username']='john_doe'
#     request.session.set_expiry(6)  # Session expires in 5 minutes
#     return HttpResponse("Session Set")

# def get_session(request):
#     username=request.session.get('username','guest')
#     return HttpResponse(f"Hello , {username} !")
