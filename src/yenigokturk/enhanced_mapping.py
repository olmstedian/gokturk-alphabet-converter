# Enhanced Yeni Göktürk Mapping with PUA Differentiation
# Private Use Area (PUA) Range: U+E000-U+F8FF
# Using U+E000-U+E0FF for Yeni Göktürk extensions

import unicodedata

COMB_DOT      = "\u0307"
COMB_DIA      = "\u0308"
COMB_MACRON   = "\u0304"
COMB_MACRON_B = "\u0331"

# PUA Base Characters for Differentiation
PUA_F = "\uE001"  # New base for 'f' (derived from historical variant)
PUA_H = "\uE002"  # New base for 'h' (derived from historical variant)
PUA_J = "\uE003"  # New base for 'j' (derived from historical variant)
PUA_V = "\uE004"  # New base for 'v' (derived from historical variant)
PUA_Z = "\uE005"  # New base for 'z' (derived from historical variant)
PUA_W = "\uE006"  # New base for 'w' (derived from historical variant)

# Fallback characters for systems that don't support PUA
FALLBACK_F = "𐰴" + COMB_DOT  # Use existing F base with dot
FALLBACK_H = "𐰴"  # Use existing H base
FALLBACK_J = "𐰖" + COMB_DIA  # Use existing J base with diaeresis
FALLBACK_V = "𐰖" + COMB_DOT  # Use existing V base with dot
FALLBACK_Z = "𐰖" + "\u0332"  # Use existing Z base with double underline
FALLBACK_W = "𐰖" + COMB_MACRON  # Use existing W base with macron

ENHANCED_RUNES = {
    # Vowels (using standard Göktürk runes)
    "a": "𐰀",
    "e": "𐰀" + COMB_DIA,  # diaeresis marks the front vowel (consistent with basic mapping)
    "ı": "𐰁",
    "i": "𐰁" + COMB_DOT,
    "o": "𐰃",
    "ö": "𐰃" + COMB_DIA,
    "u": "𐰄",
    "ü": "𐰄" + COMB_DIA,
    
    # Consonants with differentiated bases
    "b": "𐰂",
    "p": "𐰂" + COMB_DOT,
    "c": "𐰲" + COMB_MACRON,
    "ç": "𐰲",
    "d": "𐰓" + COMB_MACRON_B,
    "f": FALLBACK_F,  # Use fallback F with dot
    "g": "𐰆",
    "ğ": "𐰆" + COMB_MACRON,
    "h": FALLBACK_H,  # Use fallback H
    "j": FALLBACK_J,  # Use fallback J with diaeresis
    "k": "𐰚",  # Existing separate k rune
    "l": "𐰋",
    "m": "𐰢",
    "n": "𐰣",
    "r": "𐰼",
    "s": "𐰽",
    "ş": "𐰽" + COMB_DOT,
    "t": "𐰓",
    "v": FALLBACK_V,  # Use fallback V with dot
    "y": "𐰖",
    "z": FALLBACK_Z,  # Use fallback Z with double underline
    
    # Additional characters
    "w": FALLBACK_W,  # Use fallback W with macron
    "x": "𐰽" + COMB_MACRON,
    "q": "𐰆" + COMB_MACRON_B,
}

# PUA Glyph Specifications
PUA_SPECIFICATIONS = {
    "PUA_F": {
        "unicode": "U+E001",
        "description": "Historical F-variant base",
        "design_note": "Derived from Orkhon F with modified stroke pattern",
        "ascii_art": """
    ╱╲
   ╱  ╲
  ╱____╲
        """
    },
    "PUA_H": {
        "unicode": "U+E002", 
        "description": "Historical H-variant base",
        "design_note": "Derived from Orkhon H with vertical emphasis",
        "ascii_art": """
    ││
    ││
    ││
    └┘
        """
    },
    "PUA_J": {
        "unicode": "U+E003",
        "description": "Historical J-variant base", 
        "design_note": "Derived from Orkhon Y with hook modification",
        "ascii_art": """
    ╱╲
   ╱  ╲
  ╱____╲
    │
        """
    },
    "PUA_V": {
        "unicode": "U+E004",
        "description": "Historical V-variant base",
        "design_note": "Derived from Orkhon Y with V-shape modification",
        "ascii_art": """
    ╱╲
   ╱  ╲
  ╱____╲
   ╲  ╱
    ╲╱
        """
    },
    "PUA_Z": {
        "unicode": "U+E005",
        "description": "Historical Z-variant base",
        "design_note": "Derived from Orkhon Y with Z-shape modification",
        "ascii_art": """
    ╱╲
   ╱  ╲
  ╱____╲
   ╲  ╱
    ╲╱
   ╱  ╲
  ╱____╲
        """
    },
    "PUA_W": {
        "unicode": "U+E006",
        "description": "Historical W-variant base",
        "design_note": "Derived from Orkhon Y with double-V modification",
        "ascii_art": """
    ╱╲╱╲
   ╱  ╲  ╲
  ╱____╲__╲
        """
    }
}

# Reverse mapping for enhanced runes
ENHANCED_REVERSE_RUNES = {v: k for k, v in ENHANCED_RUNES.items()}

# Also add fallback reverse mappings
FALLBACK_REVERSE_RUNES = {
    FALLBACK_F: 'f',
    FALLBACK_H: 'h', 
    FALLBACK_J: 'j',
    FALLBACK_V: 'v',
    FALLBACK_Z: 'z',
    FALLBACK_W: 'w',
}

def get_enhanced_transliteration(text: str, use_fallback: bool = False) -> str:
    """Enhanced transliteration with PUA differentiation"""
    if not text:
        return ""
    
    # Use fallback mappings if requested
    if use_fallback:
        fallback_runes = ENHANCED_RUNES.copy()
        fallback_runes.update({
            'f': FALLBACK_F,
            'h': FALLBACK_H,
            'j': FALLBACK_J,
            'v': FALLBACK_V,
            'z': FALLBACK_Z,
            'w': FALLBACK_W,
        })
    else:
        fallback_runes = ENHANCED_RUNES
    
    result = ""
    for char in text:
        lower_char = char.lower()
        if lower_char in fallback_runes:
            result += fallback_runes[lower_char]
        else:
            result += char
    return result

def get_enhanced_reverse_transliteration(text: str, use_fallback: bool = False) -> str:
    """Enhanced reverse transliteration with PUA support"""
    if not text:
        return ""
    
    # Normalize the text to handle combining characters
    normalized = unicodedata.normalize("NFC", text)
    
    # Create reverse mapping with longest matches first
    if use_fallback:
        # Include fallback mappings
        all_reverse_runes = {**ENHANCED_REVERSE_RUNES, **FALLBACK_REVERSE_RUNES}
    else:
        all_reverse_runes = ENHANCED_REVERSE_RUNES
    
    sorted_runes = sorted(all_reverse_runes.keys(), key=len, reverse=True)
    
    result = ""
    i = 0
    while i < len(normalized):
        char = normalized[i]
        
        # Check if this character starts a rune sequence
        found_rune = None
        for rune in sorted_runes:
            if normalized[i:i+len(rune)] == rune:
                found_rune = all_reverse_runes[rune]
                i += len(rune)
                break
        
        if found_rune is not None:
            result += found_rune
        else:
            result += char
            i += 1
    
    return result 