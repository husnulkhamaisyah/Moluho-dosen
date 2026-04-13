"""
URL configuration for moluho project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from dashboard.views import dashboard
from accounts.views import login_view, logout_view, dashboard_superadmin, dashboard_admin, dashboard_pegawai


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('superadmin/', dashboard_superadmin, name='dashboard_superadmin'),
    path('', include('accounts.urls')),
    path('master/', include('master.urls')),
    path('pegawai/', include('pegawai.urls')),
    path('admin-dashboard/', dashboard_admin, name='dashboard_admin'),
    path('pegawai/', dashboard_pegawai, name='dashboard_pegawai'),
    path('riwayat/', include('riwayat.urls'))
]
