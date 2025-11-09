# src/yenigokturk/mapping.py
COMB_DOT      = "\u0307"
COMB_DIA      = "\u0308"
COMB_MACRON   = "\u0304"
COMB_MACRON_B = "\u0331"

RUNES = {
    # Vowels
    "a": "𐰀",
    "e": "𐰀" + COMB_DIA,  # diaeresis marks the front vowel
    "ı": "𐰁",
    "i": "𐰁" + COMB_DOT,
    "o": "𐰃",
    "ö": "𐰃" + COMB_DIA,
    "u": "𐰄",
    "ü": "𐰄" + COMB_DIA,
    
    # Consonants
    "b": "𐰂",
    "p": "𐰂" + COMB_DOT,
    "c": "𐰲" + COMB_MACRON,
    "ç": "𐰲",
    "d": "𐰓" + COMB_MACRON_B,  # T-gövdesi + alt çizgi
    "f": "𐰴" + COMB_DOT,
    "g": "𐰆",
    "ğ": "𐰆" + COMB_MACRON,
    "h": "𐰴",
    "j": "𐰖" + COMB_DIA,
    "k": "𐰚",  # ayrı Göktürk Q gövdesi, noktasız
    "l": "𐰋",
    "m": "𐰢",
    "n": "𐰣",
    "r": "𐰼",
    "s": "𐰽",
    "ş": "𐰽" + COMB_DOT,
    "t": "𐰓",  # Changed from "𐰃" to "𐰓"
    "v": "𐰖" + COMB_DOT,
    "y": "𐰖",
    "z": "𐰖" + "\u0332",  # çift alt çizgi ile z
    
    # Additional characters
    "w": "𐰖" + COMB_MACRON,
    "x": "𐰽" + COMB_MACRON,
    "q": "𐰆" + COMB_MACRON_B,
}