from rest_framework import serializers
from campaigns.models import Campaign, Donation

class DonationSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        model = Donation
        fields = ['id', 'amount', 'user_username', 'created_at']

class CampaignSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        model = Campaign
        fields = '__all__'
        read_only_fields = ['user', 'is_active', 'is_approved', 'raised_amount', 'created_at']
