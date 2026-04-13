from .models import Tpegawai, Tdokumenpegawai
from django.shortcuts import render, redirect, get_object_or_404
from .forms import PegawaiForm, DokumenPegawaiForm
from django.utils.timezone import now

def pegawai_list(request):
    data = Tpegawai.objects.select_related('tagama', 'tjk', 'trolepegawai')
    return render(request, 'pegawai/list.html', {'data': data})

def pegawai_create(request):
    form = PegawaiForm(request.POST or None)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.created_at = now()
        obj.updated_at = now()
        obj.save()
        return redirect('pegawai_list')

    return render(request, 'pegawai/add.html', {
        'form': form,
        'title': 'Tambah Pegawai'
    })


def pegawai_update(request, pk):
    data = get_object_or_404(Tpegawai, pk=pk)
    form = PegawaiForm(request.POST or None, instance=data)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.updated_at = now()
        obj.save()
        return redirect('pegawai_list')

    return render(request, 'pegawai/add.html', {
        'form': form,
        'title': 'Edit Pegawai'
    })


def pegawai_delete(request, pk):
    data = get_object_or_404(Tpegawai, pk=pk)
    data.delete()
    return redirect('pegawai_list')


# LIST
def dokumenpegawai_list(request):
    data = Tdokumenpegawai.objects.select_related('tpegawai', 'tjenisdokumen')
    return render(request, 'dokumenpegawai/list.html', {'data': data})


# CREATE
def dokumenpegawai_create(request):
    form = DokumenPegawaiForm(request.POST or None)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.created_at = now()
        obj.updated_at = now()
        obj.save()
        return redirect('dokumenpegawai_list')

    return render(request, 'dokumenpegawai/add.html', {
        'form': form,
        'title': 'Tambah Dokumen Pegawai'
    })


# UPDATE
def dokumenpegawai_update(request, pk):
    data = get_object_or_404(Tdokumenpegawai, pk=pk)
    form = DokumenPegawaiForm(request.POST or None, instance=data)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.updated_at = now()
        obj.save()
        return redirect('dokumenpegawai_list')

    return render(request, 'dokumenpegawai/add.html', {
        'form': form,
        'title': 'Edit Dokumen Pegawai'
    })


# DELETE
def dokumenpegawai_delete(request, pk):
    data = get_object_or_404(Tdokumenpegawai, pk=pk)
    data.delete()
    return redirect('dokumenpegawai_list')
