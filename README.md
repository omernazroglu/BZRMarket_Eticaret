<div align="center">
  <h1 align="center">🛒 BZR Market E-Ticaret Platformu</h1>
  <p align="center">
    <strong>Kullanıcı dostu, modern ve esnek bir E-Ticaret & Alışveriş altyapısı.</strong>
  </p>
</div>

## 📝 Hakkında
**BZR Market E-Ticaret**, ürün kategorizasyonu, sepet işlemleri ve sipariş takip adımlarını barındıran, Django tabanlı kapsamlı bir e-ticaret uygulamasıdır.

## 🚀 Özellikler
- **Kategori ve Ürün Yönetimi:** Ürünleri kategorilere ayırarak düzenli bir katalog yapısı oluşturma ve görselleriyle beraber ürün sergileme.
- **Sepet Sistemi:** Her kullanıcıya özel sepete ürün ekleyebilme, ürün adetlerini yönetebilme.
- **Sipariş ve Teslimat:** Kullanıcıların adres bilgileri ve kargo firması (Yurtiçi, Aras, MNG vb.) seçimi ile kolayca sipariş oluşturabilmesi.
- **Ödeme Takibi:** Siparişlerin "ödendi" veya "ödenmedi" durumlarının arka planda güvenle izlenebilmesi.

## 💻 Teknoloji Yığını
- **Backend:** Python, Django
- **Veritabanı:** SQLite (Geliştirme Ortamı)

## 🛠️ Kurulum
Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları uygulayın:

```bash
# Repoyu klonlayın
git clone https://github.com/omernazroglu/BZRMarket_Eticaret.git

# Proje dizinine girin
cd BZRMarket_Eticaret

# Sanal ortam oluşturup aktif edin (Tavsiye edilir)
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Gerekli bağımlılıkları yükleyin (requirements.txt mevcutsa)
pip install django
# Veya: pip install -r requirements.txt

# Veritabanını oluşturun
python manage.py migrate

# Sunucuyu başlatın
python manage.py runserver
```

## 👨‍💻 Geliştirici
- [Ömer Nazıroğlu](https://github.com/omernazroglu)
