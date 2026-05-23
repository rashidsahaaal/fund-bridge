from django.contrib import admin
from .models import Campaign

# Register your models here.
@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'goal_amount', 'is_approved', 'is_active', 'created_at')
    list_filter = ('is_approved', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'user__username')
    actions = ['approve_campaigns', 'reject_campaigns']

    def approve_campaigns(self, request, queryset):
        queryset.update(is_approved=True)
    approve_campaigns.short_description = "Approve selected campaigns"

    def reject_campaigns(self, request, queryset):
        queryset.update(is_active=False)
    reject_campaigns.short_description = "Reject selected campaigns"

from .models import Donation

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('campaign', 'user', 'amount', 'payment_id', 'created_at')
    list_filter = ('created_at', 'campaign')
    search_fields = ('campaign__title', 'user__username', 'payment_id')