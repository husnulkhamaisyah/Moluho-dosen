from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from pegawai.models import (Users)
from django.shortcuts import render, redirect, get_object_or_404
from .forms import AdminForm

# ================= LOGIN =================
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # cek role user
            if user.is_superuser:
                return redirect('dashboard_superadmin')

            elif user.is_staff:
                return redirect('dashboard_admin')

            else:
                return redirect('dashboard_pegawai')

        else:
            return render(request, 'login.html', {
                'error': 'Username atau password salah'
            })

    return render(request, 'login.html')


# ================= LOGOUT =================
def logout_view(request):
    logout(request)
    return redirect('login')


# ================= DASHBOARD SUPER ADMIN =================
@login_required
def dashboard_superadmin(request):
    return render(request, 'dashboard/superadmin.html')


def manajemen_admin(request):
    data = Users.objects.filter(role='admin')
    return render(request, 'admin/index.html', {'data': data})

# CREATE
def tambah_admin(request):
    form = AdminForm(request.POST or None, initial={'role': 'admin'})
    if form.is_valid():
        form.save()
        return redirect('manajemen_admin')
    return render(request, 'admin/form.html', {'form': form, 'title': 'Tambah Admin'})

# UPDATE
def edit_admin(request, id):
    user = get_object_or_404(Users, id_user=id)
    form = AdminForm(request.POST or None, instance=user)
    if form.is_valid():
        form.save()
        return redirect('manajemen_admin')
    return render(request, 'admin/form.html', {'form': form, 'title': 'Edit Admin'})

# DELETE
def hapus_admin(request, id):
    user = get_object_or_404(Users, id_user=id)
    user.delete()
    return redirect('manajemen_admin')


# ================= DASHBOARD ADMIN =================
@login_required
def dashboard_admin(request):
    context = {
        'pegawai': 10,
        'dokumen': 5,
        'pengajuan': 3
    }
    return render(request, 'dashboard/admin.html', context)


# ================= DASHBOARD PEGAWAI =================
@login_required
def dashboard_pegawai(request):
    return render(request, 'dashboard/pegawai.html')