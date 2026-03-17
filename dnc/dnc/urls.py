"""
URL configuration for dnc project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from netflix_client.views import (
    client_signup, client_login, client_logout,
    client_dashboard, apply_subscription, client_home
)
from netflix_admin.views import (
    admin_signup, admin_login, admin_dashboard,
    approve_application, reject_application, admin_logout
)

urlpatterns = [
    # ---------------- Django default admin ----------------
    path('django-admin/', admin.site.urls),

    # ---------------- Client URLs ----------------
    path('client/home/', client_home, name='client_home'),
    path('client/signup/', client_signup, name='client_signup'),
    path('client/login/', client_login, name='client_login'),
    path('client/logout/', client_logout, name='client_logout'),
    path('client/dashboard/', client_dashboard, name='client_dashboard'),
    path('client/apply/<int:plan_id>/', apply_subscription, name='apply_subscription'),

    # ---------------- Admin URLs ----------------
    path('server/signup/', admin_signup, name='admin_signup'),
    path('server/login/', admin_login, name='admin_login'),
    path('server/dashboard/', admin_dashboard, name='admin_dashboard'),
    path('server/approve/<int:app_id>/', approve_application, name='approve_application'),
    path('server/reject/<int:app_id>/', reject_application, name='reject_application'),
    path('server/logout/', admin_logout, name='admin_logout'),
]
