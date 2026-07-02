from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profil, Adres
from .forms import KullaniciGuncellemeForm, ProfilGuncellemeForm, AdresEklemeForm # Formlarımızı çağırdık

def kayit_ol(request):
    if request.method == 'POST':
        # Kullanıcı formu doldurup gönderdiyse
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Hesabınız başarıyla oluşturuldu! Şimdi giriş yapabilirsiniz.')
            # Kayıt sonrası ana sayfaya (veya giriş sayfasına) yönlendir
            return redirect('ana_sayfa')
    else:
        # Kullanıcı sayfaya ilk defa giriyorsa boş form göster
        form = UserCreationForm()
        
    return render(request, 'kayit_ol.html', {'form': form})



@login_required(login_url='/giris/')
def profil_sayfasi(request):
    # 1. Kullanıcının profilini alıyoruz (Eğer henüz profili yoksa otomatik boş bir tane oluşturur)
    profil, olusturuldu_mu = Profil.objects.get_or_create(kullanici=request.user)
    
    # 2. Kullanıcının eklediği tüm adresleri filtreleyerek çekiyoruz
    adresler = Adres.objects.filter(kullanici=request.user)
    
    context = {
        'profil': profil,
        'adresler': adresler
    }
    return render(request, 'profil.html', context)

@login_required(login_url='/giris/')
def profil_guncelle(request):
    profil, olusturuldu_mu = Profil.objects.get_or_create(kullanici=request.user)
    
    if request.method == 'POST':
        k_form = KullaniciGuncellemeForm(request.POST, instance=request.user)
        p_form = ProfilGuncellemeForm(request.POST, instance=profil)
        
        if k_form.is_valid() and p_form.is_valid():
            k_form.save()
            p_form.save()
            messages.success(request, 'Kişisel bilgileriniz güncellendi!')
            return redirect('profil')
    else:
        k_form = KullaniciGuncellemeForm(instance=request.user)
        p_form = ProfilGuncellemeForm(instance=profil)
        
    return render(request, 'profil_guncelle.html', {'k_form': k_form, 'p_form': p_form})

@login_required(login_url='/giris/')
def adres_ekle(request):
    if request.method == 'POST':
        form = AdresEklemeForm(request.POST)
        if form.is_valid():
            # Formu hemen kaydetme, önce hangi kullanıcıya ait olduğunu belirle
            yeni_adres = form.save(commit=False)
            yeni_adres.kullanici = request.user
            yeni_adres.save()
            messages.success(request, 'Yeni adresiniz eklendi!')
            return redirect('profil')
    else:
        form = AdresEklemeForm()
        
    return render(request, 'adres_ekle.html', {'form': form})