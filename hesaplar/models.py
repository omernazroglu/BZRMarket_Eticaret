from django.db import models
from django.contrib.auth.models import User


class Profil(models.Model):
# Her kullanıcının sadece 1 profili olur (OneToOneField)
    kullanici = models.OneToOneField(User, on_delete=models.CASCADE)
    telefon = models.CharField(max_length=15, blank=True, null=True)
    dogum_tarihi = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.kullanici.username} Profili"

# Kullanıcının adreslerini tutacağımız tablo (Bir kişinin birden fazla adresi olabilir)
class Adres(models.Model):
    # Bir kullanıcıya ait birden fazla adres olabileceği için ForeignKey kullanıyoruz
    kullanici = models.ForeignKey(User, on_delete=models.CASCADE)
    baslik = models.CharField(max_length=50, help_text="Örn: Ev Adresim, İş Adresim")
    acik_adres = models.TextField()
    sehir = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.baslik} - {self.kullanici.username}"