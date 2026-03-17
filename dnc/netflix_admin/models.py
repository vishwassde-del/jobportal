from django.db import models
from netflix_client.models import SubscriptionApplication

class AdminUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    is_super_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class SubscriptionApproval(models.Model):
    application = models.OneToOneField(
        SubscriptionApplication, 
        on_delete=models.CASCADE, 
        related_name="approval"
    )
    approved_by = models.ForeignKey(
        AdminUser, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )
    approved_on = models.DateTimeField(auto_now_add=True)
    remarks = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Approval for {self.application.client.username}"