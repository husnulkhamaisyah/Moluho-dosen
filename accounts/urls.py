from django.urls import path
from . import views

urlpatterns = [
    path('superadmin/', views.dashboard_superadmin, name='dashboard_superadmin'),
    path('admin/', views.dashboard_admin, name='dashboard_admin'),
    path('pegawai/', views.dashboard_pegawai, name='dashboard_pegawai'),
    path('admin/', views.manajemen_admin, name='manajemen_admin'),
    path('admin/tambah/', views.tambah_admin, name='tambah_admin'),
    path('admin/edit/<int:id>/', views.edit_admin, name='edit_admin'),
    path('admin/hapus/<int:id>/', views.hapus_admin, name='hapus_admin'),
]