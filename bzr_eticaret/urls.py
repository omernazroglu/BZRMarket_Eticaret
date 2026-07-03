from django.contrib import admin
from django.urls import path
from eticaret import views # Görünümlerimizi içeri aktarıyoruz
from eticaret import views as magaza_views # magaza views'ı böyle tanımladık karışmasın diye
from hesaplar import views as hesaplar_views # hesaplar views'ı ekledik
from django.contrib.auth import views as auth_views # Django'nun hazır giriş/çıkış sistemlerini çağırıyoruz

urlpatterns = [
    path('admin/', admin.site.urls),
    # Siteye ilk girildiğinde (boş rota) ana_sayfa fonksiyonunu çalıştır
    path('', views.ana_sayfa, name='ana_sayfa'), 
    path('urun/<int:id>/', views.urun_detay, name='urun_detay'),
    path('kayit/', hesaplar_views.kayit_ol, name='kayit_ol'),
    path('giris/', auth_views.LoginView.as_view(template_name='giris_yap.html'), name='giris'),
    # Yeni Eklediğimiz Çıkış Rotası:
    path('cikis/', auth_views.LogoutView.as_view(next_page='/'), name='cikis'),
    # Mevcut diğer rotalarının altına ekle:
    path('sepete-ekle/<int:urun_id>/', magaza_views.sepete_ekle, name='sepete_ekle'),
    # Mevcut rotalarının arasına ekle:
    path('sepetim/', magaza_views.sepet_detay, name='sepet_detay'),
    # Rotaların arasına ekle:
    path('teslimat/', magaza_views.teslimat, name='teslimat'),
    # Mevcut rotalarının arasına ekle:
    path('profil/', hesaplar_views.profil_sayfasi, name='profil'),
    path('profil/guncelle/', hesaplar_views.profil_guncelle, name='profil_guncelle'),
    path('profil/adres-ekle/', hesaplar_views.adres_ekle, name='adres_ekle'),
    path('urun-ekle/', magaza_views.urun_ekle, name='urun_ekle'),
    path('urun-duzenle/<int:id>/', magaza_views.urun_duzenle, name='urun_duzenle'),
    path('urun-sil/<int:id>/', magaza_views.urun_sil, name='urun_sil'),
    # Mevcut rotalarının arasına ekle:
    path('odeme/<int:siparis_id>/', magaza_views.odeme_yap, name='odeme_yap'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)