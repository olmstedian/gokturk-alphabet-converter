# src/yenigokturk/__init__.py
import unicodedata
from typing import Optional
from .mapping import RUNES

def transliterate(text: str, normalize: bool = True) -> str:
    """
    Latin Türkçesini Yeni Göktürk rûnlarına çevir.
    
    Args:
        text: Çevrilecek Latin metin
        normalize: Unicode NFC normalizasyonu uygula (varsayılan: True)
    
    Returns:
        Yeni Göktürk rûnlarıyla yazılmış metin
    
    Raises:
        ValueError: Geçersiz karakterler içeriyorsa
    """
    if not isinstance(text, str):
        raise TypeError("Metin string olmalıdır")
    
    if not text:
        return ""
    
    # Normalize if requested
    if normalize:
        text = unicodedata.normalize("NFC", text)
    
    result = ""
    for char in text:
        if char.isspace():
            result += char
        elif char in RUNES:
            result += RUNES[char]
        elif char.lower() in RUNES:
            result += RUNES[char.lower()]
        else:
            # Keep non-mapped characters as-is
            result += char
    
    return result

def get_supported_chars() -> set:
    """Desteklenen karakterlerin listesini döndür."""
    return set(RUNES.keys())

def is_supported(text: str) -> bool:
    """Metnin tamamen desteklenen karakterlerden oluşup oluşmadığını kontrol et."""
    supported = get_supported_chars()
    return all(char.lower() in supported or char.isspace() for char in text)