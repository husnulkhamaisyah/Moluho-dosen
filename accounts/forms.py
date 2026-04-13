from django import forms
from pegawai.models import Users, Trolepegawai
from django.contrib.auth.hashers import make_password

class AdminForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Users
        fields = ['username', 'password', 'role']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.password = make_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user
        
class RoleForm(forms.ModelForm):
    class Meta:
        model = Trolepegawai
        fields = ['role_aktif']
        widgets = {
            'role_aktif': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan nama role'
            })
        }