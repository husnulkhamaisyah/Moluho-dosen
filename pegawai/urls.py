from django.urls import path
from . import views

urlpatterns = [

    # PEGAWAI
    path('pegawai/', views.pegawai_list, name='pegawai_list'),
    path('pegawai/add/', views.pegawai_create, name='pegawai_create'),
    path('pegawai/edit/<int:pk>/', views.pegawai_update, name='pegawai_update'),
    path('pegawai/delete/<int:pk>/', views.pegawai_delete, name='pegawai_delete'),
    path('dokumenpegawai/', views.dokumenpegawai_list, name='dokumenpegawai_list'),
    path('dokumenpegawai/add/', views.dokumenpegawai_create, name='dokumenpegawai_create'),
    path('dokumenpegawai/edit/<int:pk>/', views.dokumenpegawai_update, name='dokumenpegawai_update'),
    path('dokumenpegawai/delete/<int:pk>/', views.dokumenpegawai_delete, name='dokumenpegawai_delete'),

]