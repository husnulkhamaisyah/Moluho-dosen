from django.shortcuts import render
from pegawai.models import Tpegawai
from pegawai.models import Tdokumenpegawai

def dashboard(request):

    jumlah_pegawai = Tpegawai.objects.count()
    jumlah_dokumen = Tdokumenpegawai.objects.count()

    context = {
        'pegawai': jumlah_pegawai,
        'dokumen': jumlah_dokumen
    }

    return render(request,'dashboard.html',context)