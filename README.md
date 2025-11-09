# gokturk-alphabet-converter

Latin Türkçe ↔ Yeni Göktürk rûnları çevirici

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

## Özellikler

- Latin Türkçe metinleri Yeni Göktürk rûnlarına çevirme
- Yeni Göktürk rûnlarından Latin Türkçe'ye geri çevirme
- Türkçe karakterlerin tam desteği (ç, ğ, ı, ö, ş, ü)
- Unicode NFC normalizasyonu
- Komut satırı arayüzü
- Python API'si
- Kapsamlı test coverage

## Kurulum

> Not: Paket iç adı hâlen `yenigokturk` olduğu için CLI ve import örnekleri değişmemiştir.

```bash
# pip ile kurulum (PyPI yayınlandığında)
pip install gokturk-alphabet-converter

# Geliştirme için
git clone https://github.com/olmstedian/gokturk-alphabet-converter.git
cd gokturk-alphabet-converter
pip install -e ".[dev]"
```

## Kullanım

### Komut Satırı

```bash
# Temel kullanım
gokturk "merhaba dünya"

# Ters çeviri (Göktürk → Latin)
gokturk --reverse "𐰢𐰀𐰼𐰴𐰂𐰀 𐰃𐰄𐰣𐰖𐰀"

# Dosyadan okuma
echo "merhaba" | gokturk

# Desteklenen karakterleri listele
gokturk --list-chars

# Metin kontrolü
gokturk --check "merhaba dünya"
```

### Python API

```python
from yenigokturk import transliterate, reverse_transliterate

# Latin → Göktürk
text = "merhaba dünya"
runes = transliterate(text)
print(runes)

# Göktürk → Latin
latin = reverse_transliterate(runes)
print(latin)

# Desteklenen karakterleri kontrol et
from yenigokturk import is_supported, get_supported_chars

print(is_supported("merhaba"))  # True
print(get_supported_chars())    # {'a', 'b', 'c', ...}
```

## Desteklenen Karakterler

### Türkçe Harfler

- **Sesli harfler**: a, e, ı, i, o, ö, u, ü
- **Sessiz harfler**: b, c, ç, d, f, g, ğ, h, j, k, l, m, n, p, r, s, ş, t, v, y, z

### Ek Karakterler

- **Latin harfler**: w, x, q
- **Rakamlar**: 0-9 (Arap rakamları olarak korunur, çevrilmez)

## Geliştirme

### Test Çalıştırma

```bash
# Tüm testleri çalıştır
pytest

# Coverage ile test
pytest --cov=yenigokturk

# Belirli test dosyası
pytest tests/test_transliterate.py
```

### Kod Formatı

```bash
# Black ile format
black src/ tests/

# isort ile import sıralama
isort src/ tests/

# Ruff ile linting
ruff check src/ tests/
```

### Tip Kontrolü

```bash
mypy src/
```

## Proje Yapısı

```bash
gokturk-alphabet-converter/
├── src/yenigokturk/
│   ├── __init__.py      # Ana API
│   ├── mapping.py       # Karakter eşleştirmeleri
│   ├── reverse.py       # Ters çeviri
│   └── cli.py          # Komut satırı arayüzü
├── tests/
│   └── test_transliterate.py
├── pyproject.toml
└── README.md
```

## Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## Teşekkürler

- [Unicode Göktürk Runes](https://unicode.org/charts/PDF/U10C00.pdf) için Unicode Consortium'a
- Türkçe dil desteği için katkıda bulunanlara
