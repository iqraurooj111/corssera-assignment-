"""
Little Lemon URL configuration.

/                -> static homepage (served by Django templates)
/admin/          -> Django admin
/api/            -> Menu + booking REST API (see restaurant/urls.py)
/auth/           -> Djoser registration endpoints (/auth/users/, /auth/users/me/, ...)
/auth/jwt/       -> Simple JWT token endpoints (create / refresh / verify)
"""

from django.contrib import admin
from django.urls import path, include
from restaurant.views import index

urlpatterns = [
    path('', index, name='index'),
    path('admin/', admin.site.urls),
    path('api/', include('restaurant.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
    path('auth/jwt/', include('djoser.urls.jwt')),
]
