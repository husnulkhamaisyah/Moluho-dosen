from django import forms
from pegawai.models import Tagama, Tjk, Stpegawai, Tpangkatgolongan, Tprogramstudi, Tunitkerja, Tjurusan, Tpendidikan, Tpklasifikasijabatan, Tpjabatan, Tpenghargaan, Tcuti, Tgajipokok, Tptugastambahan


#================= AGAMA =================
class TagamaForm(forms.ModelForm):
    class Meta:
        model = Tagama
        fields = ['agama']
        widgets = {
            'agama': forms.TextInput(attrs={'class': 'form-control'})
        }

#================= JENIS KELAMIN =================
class TjkForm(forms.ModelForm):
    class Meta:
        model = Tjk
        fields = ['jeniskelamin']
        widgets = {
            'jeniskelamin': forms.TextInput(attrs={'class': 'form-control'})
        }


#================= STATUS PEGAWAI =================
class StatusPegawaiForm(forms.ModelForm):
    class Meta:
        model = Stpegawai
        fields = ['statuspegawai']
        widgets = {
            'statuspegawai': forms.TextInput(attrs={'class': 'form-control'})
        }

class PangkatGolonganForm(forms.ModelForm):
    class Meta:
        model = Tpangkatgolongan
        fields = ['pangkat', 'golongan', 'ruang']

    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get('pangkat'):
            self.add_error('pangkat', 'Pangkat wajib diisi')

class PendidikanForm(forms.ModelForm):
    class Meta:
        model = Tpendidikan
        fields = '__all__'
        widgets = {
            'jenjang': forms.TextInput(attrs={'class': 'form-control'}),
        }



class UnitKerjaForm(forms.ModelForm):
    class Meta:
        model = Tunitkerja
        fields = '__all__'
        widgets = {
            'nama_unit': forms.TextInput(attrs={'class': 'form-control'}),
            'unitkerja': forms.TextInput(attrs={'class': 'form-control'}),
            'kodeunit': forms.TextInput(attrs={'class': 'form-control'}),
            'jenisunit': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_singkat': forms.TextInput(attrs={'class': 'form-control'}),
        }

class JurusanForm(forms.ModelForm):
    class Meta:
        model = Tjurusan
        fields = '__all__'
        widgets = {
            'id_fakultas': forms.Select(attrs={'class': 'form-control'}),
            'nama_jurusan': forms.TextInput(attrs={'class': 'form-control'}),
            'kode_jurusan': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ProgramStudiForm(forms.ModelForm):
    class Meta:
        model = Tprogramstudi
        fields = '__all__'
        widgets = {
            'kode_prodi': forms.TextInput(attrs={'class': 'form-control'}),
            'nama_prodi': forms.TextInput(attrs={'class': 'form-control'}),
            'id_jenjang': forms.Select(attrs={'class': 'form-control'}),
            'id_jurusan': forms.Select(attrs={'class': 'form-control'}),
        }


class KlasifikasiJabatanForm(forms.ModelForm):
    class Meta:
        model = Tpklasifikasijabatan
        fields = '__all__'
        widgets = {
            'namaklasifikasi': forms.TextInput(attrs={'class': 'form-control'}),
        }

class TpjabatanForm(forms.ModelForm):
    class Meta:
        model = Tpjabatan
        fields = '__all__'
        widgets = {
            'namajabatan': forms.TextInput(attrs={'class': 'form-control'}),
            'tunjangan': forms.TextInput(attrs={'class': 'form-control'}),
            'tpklasifikasiJabatan_id': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'namajabatan': 'Nama Jabatan',
            'tpklasifikasijabatan': 'Klasifikasi Jabatan',
            'tunjangan': 'Tunjangan',
        }

class TpenghargaanForm(forms.ModelForm):

    class Meta:
        model = Tpenghargaan
        fields = ['jenispenghargaan']
    
class CutiForm(forms.ModelForm):
    class Meta:
        model = Tcuti
        fields = ['jeniscuti']
        widgets = {
            'jeniscuti': forms.TextInput(attrs={'class': 'form-control'})
        }

class GajiPokokForm(forms.ModelForm):
    class Meta:
        model = Tgajipokok
        fields = ['mkg_tahun', 'gaji_pokok', 'tpangkatgolongan']

        labels = {
            'mkg_tahun': 'Masa Kerja (Tahun)',
            'gaji_pokok': 'Gaji Pokok',
            'tpangkatgolongan': 'Pangkat / Golongan',
        }

class TugasTambahanForm(forms.ModelForm):
    class Meta:
        model = Tptugastambahan
        fields = ['namatugastambahan']

        labels = {
            'namatugastambahan': 'Nama Tugas Tambahan',
        }

        widgets = {
            'namatugastambahan': forms.TextInput(attrs={'class': 'form-control'}),
        }