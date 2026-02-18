from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('dashboard'), name='home'),
    path('accounts/', include('accounts.urls')),
    path('core/', include('core.urls')),
    path('academics/', include('academics.urls')),
    path('fees/', include('fees.urls')),
]
