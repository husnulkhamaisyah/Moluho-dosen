from django.urls import path
from . import views

urlpatterns = [

path('hubungan/', views.hubungan_list, name='hubungan_list'),
path('hubungan/tambah/', views.hubungan_create, name='hubungan_create'),
path('hubungan/edit/<int:id>/', views.hubungan_update, name='hubungan_update'),
path('hubungan/hapus/<int:id>/', views.hubungan_delete, name='hubungan_delete'),

]