# Yeni Göktürk Frontend

Modern web arayüzü ile Latin Türkçe metinleri Yeni Göktürk rûnlarına çevirin.

## Özellikler

- ✨ **Gerçek zamanlı çeviri**: Yazarken otomatik çeviri
- 🔄 **Çift yönlü çeviri**: Latin ↔ Göktürk
- 📋 **Kopyala-yapıştır**: Tek tıkla kopyalama
- ⌨️ **Klavye kısayolları**: Hızlı erişim
- 📱 **Responsive tasarım**: Mobil uyumlu
- 🎨 **Modern arayüz**: Güzel ve kullanıcı dostu

## Kurulum

### Gereksinimler

- Python 3.7+
- Flask

### Kurulum Adımları

####  Flask'ı yükleyin

```bash
pip install flask
```

####  Sunucuyu başlatın

```bash
cd frontend
python server.py
```

#### Tarayıcıda açın

```bash
http://localhost:5000
```

## Kullanım

### Temel Kullanım

1. Latin Türkçe metninizi sol kutucuğa yazın
2. "Çevir" butonuna tıklayın veya Ctrl+Enter kullanın
3. Göktürk rûnları sağ kutucukta görünecek

### Otomatik Çeviri

- "Otomatik çeviri" seçeneğini açın
- Yazarken otomatik olarak çevrilecek

### Geri Çeviri

- Göktürk metnini düzenleyin
- "Göktürk → Latin" butonuna tıklayın

### Kopyalama

- "Kopyala" butonuna tıklayın
- Veya Ctrl+Shift+C kısayolunu kullanın

## Klavye Kısayolları

- `Ctrl + Enter`: Çevir
- `Ctrl + Shift + C`: Kopyala
- `Ctrl + L`: Temizle

## Desteklenen Karakterler

### Türkçe Harfler

- **Sesli harfler**: a, e, ı, i, o, ö, u, ü
- **Sessiz harfler**: b, c, ç, d, f, g, ğ, h, j, k, l, m, n, p, r, s, ş, t, v, y, z

### Ek Karakterler

- **Latin harfler**: w, x, q
- **Rakamlar**: 0-9 (Arap rakamları olarak korunur)

## Teknik Detaylar

### Dosya Yapısı

```bash
frontend/
├── index.html      # Ana HTML dosyası
├── style.css       # CSS stilleri
├── script.js       # JavaScript fonksiyonları
├── server.py       # Flask sunucusu
└── README.md       # Bu dosya
```

### Teknolojiler

- **HTML5**: Yapı
- **CSS3**: Stil ve animasyonlar
- **JavaScript (ES6+)**: Etkileşim ve çeviri mantığı
- **Flask**: Web sunucusu

### Tarayıcı Desteği

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## Geliştirme

### Yerel Geliştirme

```bash
# Geliştirme sunucusunu başlat
python server.py

# Tarayıcıda aç
open http://localhost:5000
```

### Dosyaları Düzenleme

- `index.html`: HTML yapısını değiştirin
- `style.css`: Görünümü özelleştirin
- `script.js`: Çeviri mantığını değiştirin

## Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun
3. Değişikliklerinizi commit edin
4. Pull request gönderin

## Lisans

MIT License - Detaylar için ana proje README'sine bakın.
