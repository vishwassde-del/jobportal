from django.db import models
from django.utils.timezone import now
from django.db.models import Q

class ClientUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class SubscriptionPlan(models.Model):
    PLAN_CHOICES = (
        ('basic', 'Basic'),
        ('standard', 'Standard'),
        ('premium', 'Premium'),
    )
    name = models.CharField(max_length=50, choices=PLAN_CHOICES)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    duration_days = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class SubscriptionApplication(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    client = models.ForeignKey(ClientUser, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    applied_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', db_index=True)

    def __str__(self):
        return f"{self.client.username} - {self.plan.name}"

class ClientSubscription(models.Model):
    client = models.ForeignKey(ClientUser, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    start_date = models.DateTimeField(default=now)
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['client'],
                condition=Q(is_active=True),
                name='one_active_subscription_per_client'
            )
        ]

    def remaining_days(self):
        # Calculation using timezone-aware 'now'
        diff = self.end_date - now()
        return max(diff.days, 0)

    @property
    def is_expired(self):
        return now() > self.end_date

    def __str__(self):
        return f"{self.client.username} - {self.plan.name}"