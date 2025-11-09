# tests/test_transliterate.py
import pytest
from yenigokturk import transliterate, get_supported_chars, is_supported
from yenigokturk.reverse import reverse_transliterate

def test_basic_transliteration():
    """Temel çeviri testleri"""
    assert transliterate("merhaba") != "merhaba"
    assert transliterate("") == ""
    assert transliterate("a") == "𐰀"

def test_roundtrip():
    """Gidiş-dönüş testi"""
    src = "Ben mühendis olarak yeni bir proje üzerinde çalışıyorum."
    trg = transliterate(src)
    back = reverse_transliterate(trg)
    assert back.lower() == src.lower()

def test_turkish_characters():
    """Türkçe karakterlerin testi"""
    test_cases = [
        ("ç", "𐰲"),
        ("ğ", "𐰆\u0304"),
        ("ı", "𐰁"),
        ("ö", "𐰃\u0308"),
        ("ş", "𐰽\u0307"),
        ("ü", "𐰄\u0308"),
    ]
    
    for latin, expected in test_cases:
        assert transliterate(latin) == expected

def test_case_insensitive():
    """Büyük/küçük harf duyarsızlığı testi"""
    assert transliterate("A") == transliterate("a")
    assert transliterate("Ç") == transliterate("ç")

def test_whitespace_preservation():
    """Boşlukların korunması testi"""
    text = "merhaba dünya"
    result = transliterate(text)
    assert " " in result
    assert result.split(" ")[0] != "merhaba"
    assert result.split(" ")[1] != "dünya"

def test_unsupported_characters():
    """Desteklenmeyen karakterlerin korunması testi"""
    text = "hello123@#$"
    result = transliterate(text)
    assert "123" in result  # Numbers should be preserved
    assert "@#$" in result  # Special characters should be preserved

def test_get_supported_chars():
    """Desteklenen karakterlerin listesi testi"""
    chars = get_supported_chars()
    assert isinstance(chars, set)
    assert "a" in chars
    assert "ç" in chars
    assert "ğ" in chars
    assert "ı" in chars
    assert "ö" in chars
    assert "ş" in chars
    assert "ü" in chars

def test_is_supported():
    """Desteklenen karakter kontrolü testi"""
    assert is_supported("merhaba")
    assert is_supported("çğışöü")
    assert not is_supported("hello@")  # '@' is not in mapping
    assert is_supported("")  # Empty string is supported

def test_reverse_transliteration():
    """Ters çeviri testleri"""
    # Test basic reverse
    assert reverse_transliterate("𐰀") == "a"
    assert reverse_transliterate("𐰲") == "ç"
    
    # Test with combining characters
    assert reverse_transliterate("𐰀\u0304") == "e"  # e with macron
    assert reverse_transliterate("𐰃\u0308") == "ö"  # o with diaeresis

def test_normalization():
    """Unicode normalizasyon testi"""
    text = "merhaba"
    result1 = transliterate(text, normalize=True)
    result2 = transliterate(text, normalize=False)
    assert result1 == result2  # Should be same for simple text

def test_error_handling():
    """Hata işleme testleri"""
    with pytest.raises(TypeError):
        transliterate(None)
    
    with pytest.raises(TypeError):
        transliterate(123)

def test_complex_text():
    """Karmaşık metin testi"""
    complex_text = "Türkiye Cumhuriyeti'nin başkenti Ankara'dır."
    result = transliterate(complex_text)
    back = reverse_transliterate(result)
    assert back.lower() == complex_text.lower()

def test_numbers():
    """Sayıların testi - Arap rakamları korunur"""
    numbers = "0123456789"
    result = transliterate(numbers)
    # Numbers should be preserved as-is, not transliterated
    assert result == numbers

def test_mixed_text_with_numbers():
    """Karışık metin ve sayıların testi"""
    text = "Merhaba 123 dünya!"
    result = transliterate(text)
    # Numbers should be preserved
    assert "123" in result
    # Text should be transliterated
    assert result != text
    # Roundtrip should work
    back = reverse_transliterate(result)
    assert back.lower() == text.lower()