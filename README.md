# Enerji Verimlilik Hesaplayıcısı - Flask Uygulaması

Bu proje, Python Pro Modül 3 Ders 3 kapsamında geliştirilmiş bir Flask web uygulamasıdır.

## Özellikler

- ✅ Flask rotaları (URL yönlendirmeleri)
- ✅ HTML şablonları (Jinja2)
- ✅ Form işleme ve veri toplama
- ✅ Formdan gelen verilerin kaydedilmesi
- ✅ Dinamik içerik gösterimi
- ✅ Modern ve responsive CSS tasarımı

## Kurulum

1. Gerekli paketleri yükleyin:
```bash
pip install flask
```

2. Uygulamayı çalıştırın:
```bash
python main.py
```

3. Tarayıcınızda şu adresleri ziyaret edin:
   - Ana sayfa: `http://127.0.0.1:5000/`
   - Rastgele gerçek: `http://127.0.0.1:5000/rastgele_gercek`
   - Enerji hesaplayıcısı: `http://127.0.0.1:5000/end`
   - Form: `http://127.0.0.1:5000/form`

## Proje Yapısı

```
Flask_App/
├── main.py                 # Flask uygulaması
├── form_data.txt          # Form verilerinin kaydedildiği dosya
├── templates/             # HTML şablonları
│   ├── end.html          # Giriş sayfası
│   ├── form.html         # Form sayfası
│   └── form_result.html  # Sonuç sayfası
└── static/               # Statik dosyalar
    └── css/
        └── style.css     # CSS stilleri
```

## Derste Öğrenilenler

### Sprint #1: Rotalar
- ✅ Depo dalları kavramı
- ✅ Flask rotaları (`@app.route()`)
- ✅ `url_for()` fonksiyonu kullanımı
- ✅ `render_template()` ile HTML şablonları

### Sprint #2: Formlar
- ✅ HTML form elemanları (`<form>`, `<input>`, `<label>`)
- ✅ Form metodları (GET, POST)
- ✅ `request.form` ile veri alma
- ✅ Form verilerini dosyaya kaydetme

## Ödev

### Ödev 1: Formu İyileştirme ✅
Form verilerinin txt dosyasına kaydedilmesi eklendi. Her form gönderimi `form_data.txt` dosyasına eklenir.

### Ek Ödev: CSS İyileştirme ✅
Form sonuç sayfası için modern ve responsive CSS tasarımı eklendi:
- Gradient arka plan
- Hover efektleri
- Responsive tasarım
- Modern form stilleri

## Kullanım

1. `/end` sayfasına gidin
2. "Formu doldurun" butonuna tıklayın
3. Formu doldurun (ad, e-posta, adres, tarih)
4. "Gönder" butonuna tıklayın
5. Sonuç sayfasında bilgilerinizi görün
6. Veriler `form_data.txt` dosyasına otomatik kaydedilir

## Teknik Detaylar

- **Framework**: Flask
- **Template Engine**: Jinja2
- **CSS**: Özel gradient ve modern tasarım
- **Form Doğrulama**: HTML5 required öznitelikleri
- **Veri Saklama**: Text dosyası (UTF-8)

## Notlar

- Form verileri `form_data.txt` dosyasına append modunda eklenir
- Her form gönderimi ayrı bir bölüm olarak kaydedilir
- URL yönlendirmeleri `url_for()` fonksiyonu ile dinamik olarak oluşturulur
- Tüm sayfalar responsive tasarıma sahiptir

## Geliştirici

Python Pro M3L3 - Kodland
