from django import forms
from .models import Urun

class UrunEklemeForm(forms.ModelForm):
    yeni_kategori = forms.CharField(max_length=50, required=False, widget=forms.HiddenInput())

    class Meta:
        model = Urun
        fields = ['isim', 'kategori', 'yeni_kategori', 'fiyat', 'aciklama', 'fotograf']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['kategori'].required = False

    def clean(self):
        cleaned_data = super().clean()
        kategori = cleaned_data.get('kategori')
        yeni_kategori = cleaned_data.get('yeni_kategori')

        if not kategori and not yeni_kategori:
            raise forms.ValidationError("Lütfen listeden bir kategori seçin veya yeni bir kategori adı girin.")
        
        return cleaned_data