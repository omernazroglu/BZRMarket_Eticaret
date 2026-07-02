from django import forms
from .models import Urun

class UrunEklemeForm(forms.ModelForm):
    class Meta:
        model = Urun
        fields = ['isim', 'kategori', 'fiyat', 'aciklama']