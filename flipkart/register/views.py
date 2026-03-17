from django.shortcuts import render, redirect, HttpResponse
from register.models import SignupModel, Mobile

def signup(request):
    if request.method == "POST":
        SignupModel.objects.create(
            username=request.POST.get("username"),
            email=request.POST.get("useremail"),
            password=request.POST.get("userpassword")
        )
        return redirect("loginpage")
    return render(request, "register/signup.html")

def login(request):
    if request.method == "POST":
        user = SignupModel.objects.filter(
            username=request.POST.get("username"),
            password=request.POST.get("password")
        ).first()

        if user:
            return redirect("home")
        return HttpResponse("Invalid Credentials")

    return render(request, "register/login.html")


def mobileProduct(request):
    search = request.POST.get("search")
    mobiles = Mobile.objects.filter(name__icontains=search) if search else Mobile.objects.all()
    return render(request, "register/mobile.html", {"mobiles": mobiles})

def flow(request):
    mobiles = Mobile.objects.all()  
    return render(request, "register/flow.html", {"mobiles": mobiles})