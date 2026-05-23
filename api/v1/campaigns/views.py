from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from campaigns.models import Campaign, Donation
from .serializers import CampaignSerializer, DonationSerializer
from django.conf import settings
import razorpay
from django.conf import settings



# 🔹 GET campaigns (only approved + active)
@api_view(['GET'])
def get_campaigns(request):
    campaigns = Campaign.objects.filter(is_approved=True, is_active=True)
    serializer = CampaignSerializer(campaigns, many=True, context={'request': request})
    return Response(serializer.data)


# 🔹 CREATE campaign (user creates → pending approval)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_campaign(request):
    try:
        # ✅ Use Serializer for creation (standard DRF way)
        serializer = CampaignSerializer(data=request.data, context={'request': request})
        
        if serializer.is_valid():
            # Force these fields for security/business logic
            serializer.save(
                user=request.user,
                is_approved=True,
                is_active=True
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(
            {'error': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# 🔹 APPROVE campaign (admin only)
@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def approve_campaign(request, pk):
    campaign = get_object_or_404(Campaign, id=pk)
    campaign.is_approved = True
    campaign.save()
    return Response({'message': 'Campaign approved'}, status=status.HTTP_200_OK)


# 🔹 REJECT campaign (admin only)
@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def reject_campaign(request, pk):
    campaign = get_object_or_404(Campaign, id=pk)
    campaign.is_active = False
    campaign.save()
    return Response({'message': 'Campaign rejected'}, status=status.HTTP_200_OK)


client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)

@api_view(['POST'])
def create_order(request):
    try:
        amount = request.data.get('amount')

        if not amount:
            return Response({"error": "Amount required"}, status=400)

        amount = int(amount) * 100

        order = client.order.create({
            "amount": amount,
            "currency": "INR",
            "payment_capture": 1
        })

        return Response(order)

    except Exception as e:
        return Response({"error": str(e)}, status=500)


@api_view(['POST'])
def verify_payment(request):
    try:
        res = request.data
        
        # Verify signature
        params_dict = {
            'razorpay_order_id': res['razorpay_order_id'],
            'razorpay_payment_id': res['razorpay_payment_id'],
            'razorpay_signature': res['razorpay_signature']
        }
        
        try:
            client.utility.verify_payment_signature(params_dict)
        except Exception:
            return Response({"error": "Invalid signature"}, status=400)

        # Get Campaign and User
        campaign_id = res.get('campaign_id')
        campaign = get_object_or_404(Campaign, id=campaign_id)
        
        # Determine user (optional)
        user = None
        if request.user.is_authenticated:
            user = request.user
            
        # Create Donation record
        amount = res.get('amount')
        donation = Donation.objects.create(
            campaign=campaign,
            user=user,
            amount=float(amount),
            payment_id=res['razorpay_payment_id'],
            order_id=res['razorpay_order_id'],
            signature=res['razorpay_signature']
        )
        
        # Update Campaign raised_amount
        campaign.raised_amount += float(amount)
        campaign.save()
        
        return Response({"message": "Payment verified and donation recorded"}, status=200)

    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def get_donations(request, pk):
    campaign = get_object_or_404(Campaign, id=pk)
    donations = campaign.donations.all().order_by('-created_at')[:10]
    serializer = DonationSerializer(donations, many=True)
    return Response(serializer.data)