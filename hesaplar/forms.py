from django import forms
from django.contrib.auth.models import User
from .models import Profil, Adres

# 1. Kullanıcının E-posta ve İsim bilgilerini güncellemek için form
class KullaniciGuncellemeForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

# 2. Kullanıcının Telefon ve Doğum Tarihi bilgilerini güncellemek için form
class ProfilGuncellemeForm(forms.ModelForm):
    class Meta:
        model = Profil
        fields = ['telefon', 'dogum_tarihi']

# 3. Yeni Adres Eklemek için form
class AdresEklemeForm(forms.ModelForm):
    class Meta:
        model = Adres
        fields = ['baslik', 'sehir', 'acik_adres']