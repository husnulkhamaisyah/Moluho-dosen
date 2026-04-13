from django import forms
from pegawai.models import Rhubungankeluarga

class HubunganKeluargaForm(forms.ModelForm):
    class Meta:
        model = Rhubungankeluarga
        fields = ['tpegawai', 'tkeluarga_idkeluarga']