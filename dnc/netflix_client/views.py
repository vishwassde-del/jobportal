from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.utils.timezone import now

from .models import ClientUser, SubscriptionPlan, SubscriptionApplication, ClientSubscription

# ---------------- Client Signup ----------------
def client_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not email or not password:
            messages.error(request, "All fields are required")
            return render(request, 'client/signup.html')

        if ClientUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'client/signup.html')

        if ClientUser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, 'client/signup.html')

        ClientUser.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        messages.success(request, "Signup successful. Login now.")
        return redirect('client_login')

    return render(request, 'client/signup.html')


# ---------------- Client Login ----------------
def client_login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not email or not password:
            messages.error(request, "Email and password are required")
            return render(request, 'client/login.html')

        try:
            user = ClientUser.objects.get(email=email)
            if not user.is_active:
                messages.error(request, "Account inactive")
                return render(request, 'client/login.html')

            if check_password(password, user.password):
                request.session['client_id'] = user.id
                return redirect('client_home')
            else:
                messages.error(request, "Invalid password")
        except ClientUser.DoesNotExist:
            messages.error(request, "User not found")

    return render(request, 'client/login.html')


# ---------------- Client Logout ----------------
def client_logout(request):
    request.session.flush()
    messages.info(request, "Logged out successfully")
    return redirect('client_login')


# ---------------- Client Dashboard ----------------
def client_dashboard(request):
    client_id = request.session.get('client_id')
    if not client_id:
        return redirect('client_login')

    try:
        user = ClientUser.objects.get(id=client_id)
    except ClientUser.DoesNotExist:
        request.session.flush()
        return redirect('client_login')

    active_sub = ClientSubscription.objects.filter(client=user, is_active=True).first()
    pending_app = SubscriptionApplication.objects.filter(client=user, status='pending').first()
    plans = SubscriptionPlan.objects.all()

    return render(request, 'client/dashboard.html', {
        'user': user,
        'active_sub': active_sub,
        'pending_app': pending_app,
        'plans': plans
    })


# ---------------- Apply for Subscription ----------------
def apply_subscription(request, plan_id):
    client_id = request.session.get('client_id')
    if not client_id:
        return redirect('client_login')

    try:
        user = ClientUser.objects.get(id=client_id)
        plan = SubscriptionPlan.objects.get(id=plan_id)
    except (ClientUser.DoesNotExist, SubscriptionPlan.DoesNotExist):
        messages.error(request, "Invalid plan or user")
        return redirect('client_dashboard')

    has_pending = SubscriptionApplication.objects.filter(client=user, status='pending').exists()
    has_active = ClientSubscription.objects.filter(client=user, is_active=True).exists()

    if not has_pending and not has_active:
        SubscriptionApplication.objects.create(client=user, plan=plan, status='pending')
        messages.success(request, f"Subscription request for {plan.name} submitted.")
    else:
        messages.warning(request, "You already have a pending or active subscription.")

    return redirect('client_dashboard')

def client_home(request):
    client_id = request.session.get('client_id')
    if not client_id:
        return redirect('client_login')

    try:
        user = ClientUser.objects.get(id=client_id)
    except ClientUser.DoesNotExist:
        request.session.flush()
        return redirect('client_login')

    return render(request, 'client/home.html', {
        'user': user
    })

