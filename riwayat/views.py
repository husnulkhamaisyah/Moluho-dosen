from django.shortcuts import render, redirect, get_object_or_404
from pegawai.models import Rhubungankeluarga
from .forms import HubunganKeluargaForm

# LIST
def hubungan_list(request):
    data = Rhubungankeluarga.objects.select_related('tpegawai','tkeluarga_idkeluarga')
    return render(request, 'hubungan/list.html', {'data': data})

# CREATE
def hubungan_create(request):
    form = HubunganKeluargaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('hubungan_list')
    return render(request, 'hubungan/add.html', {'form': form, 'title': 'Tambah Hubungan'})

# UPDATE
def hubungan_update(request, id):
    data = get_object_or_404(Rhubungankeluarga, id=id)
    form = HubunganKeluargaForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('hubungan_list')
    return render(request, 'hubungan/add.html', {'form': form, 'title': 'Edit Hubungan'})

# DELETE
def hubungan_delete(request, id):
    data = get_object_or_404(Rhubungankeluarga, id=id)
    data.delete()
    return redirect('hubungan_list')