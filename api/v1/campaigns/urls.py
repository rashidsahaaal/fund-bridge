from .views import *
from django.urls import path
from .views import (
    get_campaigns,
    create_campaign,
    approve_campaign,
    reject_campaign,
    create_order,
    verify_payment,
    get_donations,
)

urlpatterns = [
    path('', get_campaigns),
    path('create/', create_campaign),
    path('<int:pk>/approve/', approve_campaign),
    path('<int:pk>/reject/', reject_campaign),
    path('create-order/',create_order),
    path('verify-payment/', verify_payment),
    path('<int:pk>/donations/', get_donations),
]