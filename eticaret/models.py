from django.db import models
from django.contrib.auth.models import User


class Kategori(models.Model):
    isim=models.CharField(max_length=50)
    # Şu metodu ekle:
    def __str__(self):
        return self.isim

class Urun(models.Model):
    isim=models.CharField(max_length=50)
    aciklama=models.TextField(max_length=500)
    fiyat=models.DecimalField(max_digits=10, decimal_places=2)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    fotograf = models.ImageField(upload_to='urunler/', null=True, blank=True)
    
class Sepet(models.Model):
    # Her kullanıcının sadece bir tane aktif sepeti olur (OneToOneField)
    kullanici = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.kullanici.username} adlı kullanıcının sepeti"

class SepetUrunu(models.Model):
    # Bu ürün hangi sepete ait?
    sepet = models.ForeignKey(Sepet, on_delete=models.CASCADE)
    # Sepete eklenen ürün hangisi?
    urun = models.ForeignKey('Urun', on_delete=models.CASCADE)
    # Kaç adet eklendi?
    adet = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.adet} adet {self.urun.isim}"
    
    
class Siparis(models.Model):
    # Siparişi kim verdi?
    kullanici = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Teslimat Bilgileri
    adres = models.TextField(max_length=500, help_text="Açık adresinizi giriniz.")
    telefon = models.CharField(max_length=15)
    
    # Kargo Seçenekleri (Açılır Menü İçin)
    KARGO_SECENEKLERI = [
        ('Yurtici', 'Yurtiçi Kargo - 50 TL'),
        ('Aras', 'Aras Kargo - 40 TL'),
        ('MNG', 'MNG Kargo - 45 TL'),
    ]
    kargo_firmasi = models.CharField(max_length=20, choices=KARGO_SECENEKLERI, default='Yurtici')
    
    # Arka Plan Bilgileri
    olusturulma_tarihi = models.DateTimeField(auto_now_add=True) # Sipariş verildiği anın tarihini otomatik atar
    odendi_mi = models.BooleanField(default=False) # Aşama 5'te ödeme alınca bunu True yapacağız

    def __str__(self):
        return f"{self.kullanici.username} adlı müşterinin siparişi"    
    
    