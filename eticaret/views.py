from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required # Sadece giriş yapanları denetler
from django.contrib import messages
from .models import Urun, Sepet, SepetUrunu, Siparis, Kategori
from django.contrib.auth.decorators import user_passes_test
from .forms import UrunEklemeForm
def ana_sayfa(request):
    # Veritabanındaki tüm ürünleri çekiyoruz
    urunler = Urun.objects.all()
    
    # Bu ürünleri HTML sayfasına göndermek için paketliyoruz
    context = {
        'urunler': urunler
    }
    return render(request, 'ana_sayfa.html', context)

def urun_detay(request, id):
    # URL'den gelen ID numarasına göre sadece o ürünü bulur
    urun = get_object_or_404(Urun, id=id)
    return render(request, 'urun_detay.html', {'urun': urun})

@login_required(login_url='/giris/') # Eğer kullanıcı giriş yapmamışsa otomatik giriş sayfasına atar
def sepete_ekle(request, urun_id):
    # 1. Hangi ürünün sepete ekleneceğini buluyoruz
    urun = get_object_or_404(Urun, id=urun_id)
    
    # 2. Kullanıcının sepetini buluyoruz. (Eğer kullanıcının henüz sepeti yoksa arka planda otomatik oluşturur)
    sepet, olusturuldu_mu = Sepet.objects.get_or_create(kullanici=request.user)
    
    # 3. Bu üründen sepette zaten var mı diye kontrol ediyoruz
    sepet_urunu, urun_olusturuldu_mu = SepetUrunu.objects.get_or_create(sepet=sepet, urun=urun)
    
    # 4. Eğer ürün sepette zaten varsa, sayısını 1 artırıyoruz. Yoksa zaten 1 adet olarak eklendi.
    if not urun_olusturuldu_mu:
        sepet_urunu.adet += 1
        sepet_urunu.save()
        
    # Kullanıcıya yeşil bir mesaj gösterip aynı sayfada kalmasını sağlıyoruz
    messages.success(request, f"{urun.isim} sepetinize eklendi!")
    return redirect('urun_detay', id=urun.id)

@login_required(login_url='/giris/')
def sepet_detay(request):
    # 1. Kullanıcının sepetini buluyoruz
    sepet, olusturuldu_mu = Sepet.objects.get_or_create(kullanici=request.user)
    
    # 2. Bu sepete ait olan tüm "SepetUrunu" kayıtlarını çekiyoruz
    sepet_urunleri = SepetUrunu.objects.filter(sepet=sepet)
    
    # 3. Toplam tutarı hesaplıyoruz
    toplam_tutar = 0
    for kalem in sepet_urunleri:
        toplam_tutar += kalem.urun.fiyat * kalem.adet
        
    # 4. Verileri HTML'e gönderiyoruz
    context = {
        'sepet_urunleri': sepet_urunleri,
        'toplam_tutar': toplam_tutar
    }
    return render(request, 'sepet_detay.html', context)

@login_required(login_url='/giris/')
def teslimat(request):
    if request.method == 'POST':
        # 1. HTML formundan gelen verileri yakalıyoruz
        gelen_adres = request.POST.get('adres')
        gelen_telefon = request.POST.get('telefon')
        secilen_kargo = request.POST.get('kargo_firmasi')
        
        # 2. Yeni siparişi veritabanına kaydediyoruz
        yeni_siparis = Siparis.objects.create(
            kullanici=request.user,
            adres=gelen_adres,
            telefon=gelen_telefon,
            kargo_firmasi=secilen_kargo
        )
        
        # 3. Sipariş başarıyla verildiği için kullanıcının sepetindeki ürünleri siliyoruz (sepeti boşaltıyoruz)
        sepet, olusturuldu_mu = Sepet.objects.get_or_create(kullanici=request.user)
        SepetUrunu.objects.filter(sepet=sepet).delete()
        
        # 4. Müşteriye yeşil bir tebrik mesajı gösterip ana sayfaya yönlendiriyoruz. 
        # (İleride Aşama 5'te burayı doğrudan kredi kartı ödeme sayfasına yönlendireceğiz)
        messages.success(request, f"Tebrikler! Siparişiniz alındı. Tercihiniz: {yeni_siparis.kargo_firmasi}")
        return redirect('odeme_yap', siparis_id=yeni_siparis.id)
        
    # Eğer butona basılmadıysa (sayfaya ilk kez giriliyorsa) boş formu göster
    return render(request, 'teslimat.html')

# 1. Giren kullanıcının yetkili (admin/staff) olup olmadığını kontrol eden fonksiyon
def admin_mi(user):
    return user.is_staff

# 2. Ürün ekleme fonksiyonu (Eğer admin değilse onu login_url'ye yani giriş sayfasına atar)
@user_passes_test(admin_mi, login_url='/giris/')
def urun_ekle(request):
    if request.method == 'POST':
        form = UrunEklemeForm(request.POST, request.FILES)
        if form.is_valid():
            urun = form.save(commit=False)
            yeni_kategori = form.cleaned_data.get('yeni_kategori')
            if yeni_kategori:
                kategori, created = Kategori.objects.get_or_create(isim=yeni_kategori)
                urun.kategori = kategori
            urun.save()
            messages.success(request, 'Yeni ürün vitrine başarıyla eklendi! 🎉')
            return redirect('ana_sayfa')
    else:
        form = UrunEklemeForm()
        
    return render(request, 'urun_ekle.html', {'form': form})


@user_passes_test(admin_mi, login_url='/giris/')
def urun_duzenle(request, id):
    urun = get_object_or_404(Urun, id=id)
    if request.method == 'POST':
        form = UrunEklemeForm(request.POST, request.FILES, instance=urun)
        if form.is_valid():
            urun = form.save(commit=False)
            yeni_kategori = form.cleaned_data.get('yeni_kategori')
            if yeni_kategori:
                kategori, created = Kategori.objects.get_or_create(isim=yeni_kategori)
                urun.kategori = kategori
            urun.save()
            messages.success(request, f'"{urun.isim}" başarıyla güncellendi! ✅')
            return redirect('urun_detay', id=urun.id)
    else:
        form = UrunEklemeForm(instance=urun)
        
    return render(request, 'urun_duzenle.html', {'form': form, 'urun': urun})


@user_passes_test(admin_mi, login_url='/giris/')
def urun_sil(request, id):
    urun = get_object_or_404(Urun, id=id)
    if request.method == 'POST':
        isim = urun.isim
        urun.delete()
        messages.success(request, f'"{isim}" adlı ürün başarıyla silindi! 🗑️')
    return redirect('ana_sayfa')


@login_required(login_url='/giris/')
def odeme_yap(request, siparis_id):
    # Kullanıcının sadece KENDİ siparişini bulmasını sağlıyoruz (Güvenlik)
    siparis = get_object_or_404(Siparis, id=siparis_id, kullanici=request.user)
    
    if request.method == 'POST':
        # Müşteri "Ödemeyi Tamamla" butonuna bastıysa (Simülasyon çalıştıysa)
        siparis.odendi_mi = True
        siparis.save()
        
        # Müşteriye tebrik mesajı gösterip ana sayfaya atıyoruz
        messages.success(request, f"Harika! {siparis.id} numaralı siparişinizin ödemesi başarıyla alındı. Paketin hazırlanıyor...")
        return redirect('ana_sayfa')
        
    # Eğer butona henüz basılmadıysa ödeme sayfasını göster
    return render(request, 'odeme.html', {'siparis': siparis})