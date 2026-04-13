from django.shortcuts import render, redirect, get_object_or_404
from pegawai.models import Trolepegawai, Tagama, Tjk, Stpegawai, Tpangkatgolongan, Tprogramstudi, Tunitkerja, Tjurusan, Tpendidikan, Tpklasifikasijabatan, Tpjabatan, Tpenghargaan, Tcuti, Tgajipokok, Tptugastambahan
from .forms import TagamaForm, TjkForm, StatusPegawaiForm, PangkatGolonganForm, ProgramStudiForm, UnitKerjaForm, JurusanForm, PendidikanForm, KlasifikasiJabatanForm, TpjabatanForm, TpenghargaanForm, CutiForm, GajiPokokForm, TugasTambahanForm

def master_role(request):
    data = Trolepegawai.objects.all()
    return render(request, 'master/role/index.html', {'data': data})

def tambah_role(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        Trolepegawai.objects.create(role_aktif=role)
        return redirect('master_role')
    return render(request, 'master/role/form.html')

def edit_role(request, id):
    role = get_object_or_404(Trolepegawai, id=id)
    if request.method == 'POST':
        role.role_aktif = request.POST.get('role')
        role.save()
        return redirect('master_role')
    return render(request, 'master/role/form.html', {'role': role})

def hapus_role(request, id):
    role = get_object_or_404(Trolepegawai, id=id)
    role.delete()
    return redirect('master_role')

# LIST
def agama_list(request):
    data = Tagama.objects.all()
    return render(request, 'agama/list.html', {'data': data})

# CREATE
def agama_tambah(request):
    form = TagamaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('agama_list')
    return render(request, 'agama/add.html', {'form': form, 'title': 'Tambah Agama'})

# UPDATE
def agama_edit(request, id):
    agama = get_object_or_404(Tagama, id=id)
    form = TagamaForm(request.POST or None, instance=agama)
    if form.is_valid():
        form.save()
        return redirect('agama_list')
    return render(request, 'agama/add.html', {'form': form, 'title': 'Edit Agama'})

# DELETE
def agama_hapus(request, id):
    agama = get_object_or_404(Tagama, id=id)
    agama.delete()
    return redirect('agama_list')

# LIST
def jeniskelamin_list(request):
    data = Tjk.objects.all()
    return render(request, 'jeniskelamin/list.html', {'data': data})

# CREATE
def jeniskelamin_tambah(request):
    form = TjkForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('jeniskelamin_list')
    return render(request, 'jeniskelamin/add.html', {'form': form, 'title': 'Tambah jeniskelamin'})

# UPDATE
def jeniskelamin_edit(request, id):
    jeniskelamin = get_object_or_404(Tjk, id=id)
    form = TjkForm(request.POST or None, instance=jeniskelamin)
    if form.is_valid():
        form.save()
        return redirect('jeniskelamin_list')
    return render(request, 'jeniskelamin/add.html', {'form': form, 'title': 'Edit jenis kelamin'})

# DELETE
def jeniskelamin_hapus(request, id):
    jeniskelamin = get_object_or_404(Tjk, id=id)
    jeniskelamin.delete()
    return redirect('jeniskelamin_list')

# LIST
def status_list(request):
    data = Stpegawai.objects.all()
    return render(request, 'status/list.html', {'data': data})

# CREATE
def status_tambah(request):
    form = StatusPegawaiForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('status_list')
    return render(request, 'status/add.html', {
        'form': form,
        'title': 'Tambah Status Pegawai'
    })

# UPDATE
def status_edit(request, id):
    status = get_object_or_404(Stpegawai, id=id)
    form = StatusPegawaiForm(request.POST or None, instance=status)
    if form.is_valid():
        form.save()
        return redirect('status_list')
    return render(request, 'status/add.html', {
        'form': form,
        'title': 'Edit Status Pegawai'
    })

# DELETE
def status_hapus(request, id):
    status = get_object_or_404(Stpegawai, id=id)
    status.delete()
    return redirect('status_list')

# LIST
def pangkat_list(request):
    data = Tpangkatgolongan.objects.all()
    return render(request, 'pangkat/index.html', {'data': data})

# CREATE
def pangkat_create(request):
    form = PangkatGolonganForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('pangkat_list')
    return render(request, 'pangkat/form.html', {'form': form, 'title': 'Tambah Pangkat'})

# UPDATE
def pangkat_update(request, id):
    data = get_object_or_404(Tpangkatgolongan, id=id)
    form = PangkatGolonganForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('pangkat_list')
    return render(request,'pangkat/form.html', {'form': form, 'title': 'Edit Pangkat'})

# DELETE
def pangkat_delete(request, id):
    data = get_object_or_404(Tpangkatgolongan, id=id)
    data.delete()
    return redirect('pangkat_list')

# LIST
def pendidikan_list(request):
    data = Tpendidikan.objects.all()
    return render(request, 'pendidikan/list.html', {'data': data})

# CREATE
def pendidikan_create(request):
    form = PendidikanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('pendidikan_list')
    return render(request, 'pendidikan/add.html', {'form': form, 'title': 'Tambah Pendidikan'})

# UPDATE
def pendidikan_update(request, id):
    data = get_object_or_404(Tpendidikan, id=id)
    form = PendidikanForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('pendidikan_list')
    return render(request, 'pendidikan/add.html', {'form': form, 'title': 'Edit Pendidikan'})

# DELETE
def pendidikan_delete(request, id):
    data = get_object_or_404(Tpendidikan, id=id)
    data.delete()
    return redirect('pendidikan_list')

# LIST
def unitkerja_list(request):
    data = Tunitkerja.objects.all()
    return render(request, 'unitkerja/list.html', {'data': data})

# CREATE
def unitkerja_create(request):
    form = UnitKerjaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('unitkerja_list')
    return render(request, 'unitkerja/add.html', {'form': form, 'title': 'Tambah Fakultas / Unit Kerja'})

# UPDATE
def unitkerja_update(request, id):
    data = get_object_or_404(Tunitkerja, id=id)
    form = UnitKerjaForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('unitkerja_list')
    return render(request, 'unitkerja/add.html', {'form': form, 'title': 'Edit Fakultas / Unit Kerja'})

# DELETE
def unitkerja_delete(request, id):
    data = get_object_or_404(Tunitkerja, id=id)
    data.delete()
    return redirect('unitkerja_list')

# LIST
def jurusan_list(request):
    data = Tjurusan.objects.all()
    return render(request, 'jurusan/list.html', {'data': data})

# CREATE
def jurusan_create(request):
    form = JurusanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('jurusan_list')
    return render(request, 'jurusan/add.html', {'form': form, 'title': 'Tambah Jurusan'})

# UPDATE
def jurusan_update(request, id):
    data = get_object_or_404(Tjurusan, id_jurusan=id)
    form = JurusanForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('jurusan_list')
    return render(request, 'jurusan/add.html', {'form': form, 'title': 'Edit Jurusan'})

# DELETE
def jurusan_delete(request, id):
    data = get_object_or_404(Tjurusan, id_jurusan=id)
    data.delete()
    return redirect('jurusan_list')

# LIST
def prodi_list(request):
    data = Tprogramstudi.objects.all()
    return render(request, 'prodi/list.html', {'data': data})

# CREATE
def prodi_create(request):
    form = ProgramStudiForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('prodi_list')
    return render(request, 'prodi/add.html', {'form': form, 'title': 'Tambah Program Studi'})

# UPDATE
def prodi_update(request, id):
    data = get_object_or_404(Tprogramstudi, id_prodi=id)
    form = ProgramStudiForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('prodi_list')
    return render(request, 'prodi/add.html', {'form': form, 'title': 'Edit Program Studi'})

# DELETE
def prodi_delete(request, id):
    data = get_object_or_404(Tprogramstudi, id_prodi=id)
    data.delete()
    return redirect('prodi_list')


# LIST
def klasifikasi_list(request):
    data = Tpklasifikasijabatan.objects.all()
    return render(request, 'klasifikasi/list.html', {'data': data})


# CREATE
def klasifikasi_create(request):
    form = KlasifikasiJabatanForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('klasifikasi_list')
    return render(request, 'klasifikasi/add.html', {'form': form, 'title': 'Tambah Klasifikasi Jabatan'})

# UPDATE
def klasifikasi_update(request, id):
    data = get_object_or_404(Tpklasifikasijabatan, id=id)
    form = KlasifikasiJabatanForm(request.POST or None, instance=data)
    if form.is_valid():
        form.save()
        return redirect('klasifikasi_list')
    return render(request, 'klasifikasi/add.html', {'form': form, 'title': 'Edit Klasifikasi Jabatan'})

# DELETE
def klasifikasi_delete(request, id):
    data = get_object_or_404(Tpklasifikasijabatan, id=id)
    data.delete()
    return redirect(request, 'klasifikasi_list') 

# LIST
def jabatan_list(request):
    data = Tpjabatan.objects.all()
    return render(request, 'jabatan/list.html', {'data': data})

# CREATE
def jabatan_create(request):
    form = TpjabatanForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('jabatan_list')

    return render(request, 'jabatan/add.html', {
        'form': form,
        'title': 'Tambah Jabatan'
    })

# UPDATE
def jabatan_update(request, pk):
    data = get_object_or_404(Tpjabatan, pk=pk)
    form = TpjabatanForm(request.POST or None, instance=data)

    if form.is_valid():
        form.save()
        return redirect('jabatan_list')

    return render(request, 'jabatan/add.html', {
        'form': form,
        'title': 'Edit Jabatan'
    })

# DELETE
def jabatan_delete(request, pk):
    data = get_object_or_404(Tpjabatan, pk=pk)
    data.delete()
    return redirect(request, 'jabatan_list')

def penghargaan_list(request):
    data = Tpenghargaan.objects.all()
    return render(request, 'tpenghargaan/list.html', {'data': data})

def penghargaan_create(request):
    form = TpenghargaanForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('penghargaan_list')

    return render(request, 'tpenghargaan/add.html', {
        'form': form,
        'title': 'Tambah Jenis Penghargaan'
    })

def penghargaan_update(request, pk):
    data = get_object_or_404(Tpenghargaan, pk=pk)
    form = TpenghargaanForm(request.POST or None, instance=data)

    if form.is_valid():
        form.save()
        return redirect('penghargaan_list')

    return render(request, 'tpenghargaan/add.html', {
        'form': form,
        'title': 'Edit Jenis Penghargaan'
    })

def penghargaan_delete(request, pk):
    data = get_object_or_404(Tpenghargaan, pk=pk)
    data.delete()
    return redirect('penghargaan_list')

# LIST
def cuti_list(request):
    data = Tcuti.objects.all().order_by('-id')
    return render(request, 'cuti/list.html', {'data': data})


# CREATE
def cuti_create(request):
    form = CutiForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('cuti_list')

    return render(request, 'cuti/add.html', {'form': form})


# UPDATE
def cuti_update(request, pk):
    obj = get_object_or_404(Tcuti, pk=pk)
    form = CutiForm(request.POST or None, instance=obj)

    if form.is_valid():
        form.save()
        return redirect('cuti_list')

    return render(request, 'cuti/add.html', {'form': form})


# DELETE
def cuti_delete(request, pk):
    obj = get_object_or_404(Tcuti, pk=pk)
    obj.delete()
    return redirect('cuti_list')

# LIST
def gajipokok_list(request):
    data = Tgajipokok.objects.select_related('tpangkatgolongan').all()
    return render(request, 'gajipokok/list.html', {'data': data})


# CREATE
def gajipokok_create(request):
    form = GajiPokokForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('gajipokok_list')

    return render(request, 'gajipokok/add.html', {
        'form': form,
        'title': 'Tambah Gaji Pokok'
    })


# UPDATE
def gajipokok_update(request, pk):
    obj = get_object_or_404(Tgajipokok, pk=pk)
    form = GajiPokokForm(request.POST or None, instance=obj)

    if form.is_valid():
        form.save()
        return redirect('gajipokok_list')

    return render(request, 'gajipokok/add.html', {
        'form': form,
        'title': 'Edit Gaji Pokok'
    })


# DELETE
def gajipokok_delete(request, pk):
    obj = get_object_or_404(Tgajipokok, pk=pk)
    obj.delete()
    return redirect('gajipokok_list')


# LIST
def tugastambahan_list(request):
    data = Tptugastambahan.objects.all()
    return render(request, 'tugastambahan/list.html', {'data': data})


# CREATE
def tugastambahan_create(request):
    form = TugasTambahanForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('tugastambahan_list')

    return render(request, 'tugastambahan/add.html', {
        'form': form,
        'title': 'Tambah Tugas Tambahan'
    })


# UPDATE
def tugastambahan_update(request, pk):
    data = get_object_or_404(Tptugastambahan, pk=pk)
    form = TugasTambahanForm(request.POST or None, instance=data)

    if form.is_valid():
        form.save()
        return redirect('tugastambahan_list')

    return render(request, 'tugastambahan/add.html', {
        'form': form,
        'title': 'Edit Tugas Tambahan'
    })


# DELETE
def tugastambahan_delete(request, pk):
    data = get_object_or_404(Tptugastambahan, pk=pk)
    data.delete()
    return redirect('tugastambahan_list')