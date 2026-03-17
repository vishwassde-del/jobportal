from django.shortcuts import render,redirect,HttpResponse
from registration.models import user,UserData,Mobile
# Create your views here.

def register(request):
    if request.method=="POST":
        name=request.POST.get("username")
        email=request.POST.get("useremail")
        user.objects.create(name=name,email=email)
        return redirect("registerationpage")
    else:
        return render(request,"./registration/register.html")
def signup(request):
    if request.method=="POST":
        name=request.POST.get("username")
        email=request.POST.get("useremail")
        password=request.POST.get("userpassword")
        UserData.objects.create(username=name,email=email,password=password)
        return redirect("loginpage")
    else:
        return render(request,"./registration/signup.html")
def login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        try:
            a=UserData.objects.get(username=username)
            if a.username==username and a.password==password:
                return HttpResponse("Login Successful")
            else:
                return HttpResponse("Invalid Credentials")
        except UserData.DoesNotExist:
            return redirect("loginpage")
    else:
        return render(request,"./registration/login.html")
def mobileProduct(request):
    search=request.POST.get("search") 
    if search:
        mobiles=Mobile.objects.filter(name__icontains=search)
    else:
        mobiles=Mobile.objects.all()
    return render(request,"./registration/mobile.html",{"mobiles":mobiles})