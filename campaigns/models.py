from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('Medical', 'Medical'),
    ('Education', 'Education'),
    ('Emergency', 'Emergency'),
    ('Non-Profit', 'Non-Profit'),
]

class Campaign(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    goal_amount = models.FloatField()
    raised_amount = models.FloatField(default=0)
    image = models.ImageField(upload_to='campaigns/', null=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Medical')

    is_active = models.BooleanField(default=True)   # for hiding campaigns
    is_approved = models.BooleanField(default=False)  # admin approval

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Donation(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='donations')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    amount = models.FloatField()
    payment_id = models.CharField(max_length=100)
    order_id = models.CharField(max_length=100)
    signature = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donation of {self.amount} to {self.campaign.title}"