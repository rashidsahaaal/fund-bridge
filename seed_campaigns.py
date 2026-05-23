import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'charity_backend.settings')
django.setup()

from campaigns.models import Campaign
from django.contrib.auth.models import User

def seed():
    # Ensure there's a default user for seeded campaigns
    user, _ = User.objects.get_or_create(username='admin', defaults={'password': 'password123', 'email': 'admin@example.com'})

    campaigns = [
        {
            'title': 'Clean Water for Rural Communities',
            'description': 'Help us build sustainable wells in remote villages to provide clean and safe drinking water for thousands of families.',
            'goal_amount': 50000.00,
            'raised_amount': 12500.00,
            'image': 'https://images.unsplash.com/photo-1541888053123-5c2f5713481d?auto=format&fit=crop&q=80',
            'user': user,
            'category': 'Non-Profit',
            'is_approved': True
        },
        {
            'title': 'Education for Every Child',
            'description': 'Providing school supplies, uniforms, and scholarships to underprivileged children to ensure they get the education they deserve.',
            'goal_amount': 25000.00,
            'raised_amount': 8300.00,
            'image': 'https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&q=80',
            'user': user,
            'category': 'Education',
            'is_approved': True
        },
        {
            'title': 'Emergency Medical Relief Fund',
            'description': 'A dedicated fund to provide immediate medical assistance and life-saving treatments to those who cannot afford them.',
            'goal_amount': 100000.00,
            'raised_amount': 45000.00,
            'image': 'https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&q=80',
            'user': user,
            'category': 'Medical',
            'is_approved': True
        },
        {
            'title': 'Save the Rainforest Initiative',
            'description': 'Join our efforts to protect endangered habitats, plant trees, and preserve biodiversity in the Amazon basin.',
            'goal_amount': 75000.00,
            'raised_amount': 60000.00,
            'image': 'https://images.unsplash.com/photo-1511497584788-876760111969?auto=format&fit=crop&q=80',
            'user': user,
            'category': 'Non-Profit',
            'is_approved': True
        }
    ]

    print("Seeding campaigns...")
    for data in campaigns:
        Campaign.objects.get_or_create(
            title=data['title'],
            defaults=data
        )
    print("Seeding complete!")

if __name__ == '__main__':
    seed()
