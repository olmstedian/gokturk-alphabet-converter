# src/yenigokturk/reverse.py
import unicodedata
from .mapping import RUNES

def reverse_transliterate(text: str) -> str:
    """Yeni Göktürk rûnlarını Latin Türkçesine çevir."""
    # Normalize the text to handle combining characters properly
    normalized = unicodedata.normalize("NFC", text)
    
    # Create reverse mapping with longest matches first
    reverse_runes = {v: k for k, v in RUNES.items()}
    sorted_runes = sorted(reverse_runes.keys(), key=len, reverse=True)
    
    result = ""
    i = 0
    while i < len(normalized):
        char = normalized[i]
        
        # Check if this character starts a rune sequence
        found_rune = None
        for rune in sorted_runes:
            if normalized[i:i+len(rune)] == rune:
                found_rune = reverse_runes[rune]
                i += len(rune)
                break
        
        if found_rune is not None:
            result += found_rune
        else:
            result += char
            i += 1
    
    return result