from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.utils.timezone import now
from datetime import timedelta
from django.db import transaction

from .models import AdminUser, SubscriptionApproval
from netflix_client.models import ClientUser, SubscriptionApplication, ClientSubscription

# ---------------- Admin Signup ----------------
def admin_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not email or not password:
            messages.error(request, "All fields are required")
            return render(request, 'server/signup.html')

        if AdminUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'server/signup.html')

        if AdminUser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, 'server/signup.html')
        AdminUser.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        messages.success(request, "Admin signup successful. Login now.")
        return redirect('admin_login')

    return render(request, 'server/signup.html')


# ---------------- Admin Login ----------------
def admin_login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not email or not password:
            messages.error(request, "Email and password are required")
            return render(request, 'server/login.html')

        try:
            admin = AdminUser.objects.get(email=email)
            if not admin.is_active:
                messages.error(request, "Account inactive")
                return render(request, 'admin/login.html')

            if check_password(password, admin.password):
                request.session['admin_id'] = admin.id
                return redirect('admin_dashboard')
            else:
                messages.error(request, "Invalid password")
        except AdminUser.DoesNotExist:
            messages.error(request, "Admin not found")

    return render(request, 'server/login.html')


# ---------------- Admin Dashboard ----------------
def admin_dashboard(request):
    admin_id = request.session.get('admin_id')
    if not admin_id:
        return redirect('admin_login')

    try:
        admin = AdminUser.objects.get(id=admin_id)
    except AdminUser.DoesNotExist:
        request.session.flush()
        return redirect('admin_login')

    pending_apps = SubscriptionApplication.objects.filter(status='pending')
    active_subs = ClientSubscription.objects.filter(is_active=True)
    approvals = SubscriptionApproval.objects.all().select_related('application__client', 'approved_by').order_by('-id')

    return render(request, 'server/dashboard.html', {
        'admin': admin,
        'pending_apps': pending_apps,
        'active_subs': active_subs,
        'approvals': approvals
    })


# ---------------- Approve ----------------
def approve_application(request, app_id):
    admin_id = request.session.get('admin_id')
    if not admin_id:
        return redirect('admin_login')

    try:
        admin = AdminUser.objects.get(id=admin_id)
        application = SubscriptionApplication.objects.get(id=app_id)
    except (AdminUser.DoesNotExist, SubscriptionApplication.DoesNotExist):
        messages.error(request, "Record not found.")
        return redirect('admin_dashboard')

    with transaction.atomic():
        application.status = 'approved'
        application.save()

        if not ClientSubscription.objects.filter(client=application.client, is_active=True).exists():
            expiry = now() + timedelta(days=application.plan.duration_days)
            ClientSubscription.objects.create(
                client=application.client,
                plan=application.plan,
                start_date=now(),
                end_date=expiry,
                is_active=True
            )

        SubscriptionApproval.objects.create(
            application=application,
            approved_by=admin,
            remarks="Approved and subscription created"
        )

    messages.success(request, f"Application for {application.client.username} approved.")
    return redirect('admin_dashboard')


# ---------------- Reject ----------------
def reject_application(request, app_id):
    admin_id = request.session.get('admin_id')
    if not admin_id:
        return redirect('admin_login')

    try:
        admin = AdminUser.objects.get(id=admin_id)
        application = SubscriptionApplication.objects.get(id=app_id)
    except (AdminUser.DoesNotExist, SubscriptionApplication.DoesNotExist):
        messages.error(request, "Record not found.")
        return redirect('admin_dashboard')

    with transaction.atomic():
        application.status = 'rejected'
        application.save()

        SubscriptionApproval.objects.create(
            application=application,
            approved_by=admin,
            remarks="Rejected: Payment invalid or profile incomplete"
        )

    messages.warning(request, f"Application for {application.client.username} rejected.")
    return redirect('admin_dashboard')


# ---------------- Admin Logout ----------------
def admin_logout(request):
    request.session.flush()
    messages.info(request, "Admin logged out successfully")
    return redirect('admin_login')
