from django import forms
from .models import Tpegawai, Tdokumenpegawai 

class PegawaiForm(forms.ModelForm):
    class Meta:
        model = Tpegawai
        fields = [
            'nama_pegawai',
            'nip',
            'nik',
            'tempat_lahir',
            'tanggal_lahir',
            'notelp',
            'email',
            'alamat',
            'tagama',
            'tjk',
            'trolepegawai',
        ]

        labels = {
            'nama_pegawai': 'Nama Pegawai',
            'nip': 'NIP',
            'nik': 'NIK',
            'tempat_lahir': 'Tempat Lahir',
            'tanggal_lahir': 'Tanggal Lahir',
            'notelp': 'No Telepon',
            'email': 'Email',
            'alamat': 'Alamat',
            'tagama': 'Agama',
            'tjk': 'Jenis Kelamin',
            'trolepegawai': 'Role Pegawai',
        }

        widgets = {
            'nama_pegawai': forms.TextInput(attrs={'class': 'form-control'}),
            'nip': forms.TextInput(attrs={'class': 'form-control'}),
            'nik': forms.TextInput(attrs={'class': 'form-control'}),
            'tempat_lahir': forms.TextInput(attrs={'class': 'form-control'}),
            'tanggal_lahir': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notelp': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'tagama': forms.Select(attrs={'class': 'form-control'}),
            'tjk': forms.Select(attrs={'class': 'form-control'}),
            'trolepegawai': forms.Select(attrs={'class': 'form-control'}),
        }


class DokumenPegawaiForm(forms.ModelForm):
    class Meta:
        model = Tdokumenpegawai
        fields = [
            'tpegawai',
            'tjenisdokumen',
            'nomordokumen',
            'file_path',
            'status',
        ]

        labels = {
            'tpegawai': 'Pegawai',
            'tjenisdokumen': 'Jenis Dokumen',
            'nomordokumen': 'Nomor Dokumen',
            'file_path': 'File',
            'status': 'Status',
        }

        widgets = {
            'tpegawai': forms.Select(attrs={'class': 'form-control'}),
            'tjenisdokumen': forms.Select(attrs={'class': 'form-control'}),
            'nomordokumen': forms.TextInput(attrs={'class': 'form-control'}),
            'file_path': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.TextInput(attrs={'class': 'form-control'}),
        }