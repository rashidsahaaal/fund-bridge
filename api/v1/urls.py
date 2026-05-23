from django.urls import path, include

urlpatterns = [
    path('users/', include('api.v1.users.urls')),
    path('campaigns/', include('api.v1.campaigns.urls')),
]