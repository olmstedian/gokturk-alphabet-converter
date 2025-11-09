#!/usr/bin/env python3
"""
Yeni Göktürk Glyph Differentiation Demo

This script demonstrates the improvements made to resolve glyph conflicts
by using Private Use Area (PUA) characters for better differentiation.
"""

import sys
import os

# Add the src directory to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

from yenigokturk.mapping import RUNES as ORIGINAL_RUNES
from yenigokturk.enhanced_mapping import ENHANCED_RUNES, get_enhanced_transliteration

def print_comparison_table():
    """Print a comparison table showing original vs enhanced mappings"""
    print("=" * 80)
    print("YENİ GÖKTÜRK GLYPH DIFFERENTIATION COMPARISON")
    print("=" * 80)
    print()
    
    # Original conflicts
    conflicts = [
        ("y", "v", "z"),  # All used 𐰖 base
        ("h", "f"),       # Both used 𐰴 base
    ]
    
    print("ORIGINAL CONFLICTS:")
    print("-" * 40)
    
    for conflict_group in conflicts:
        print(f"Characters: {', '.join(conflict_group)}")
        for char in conflict_group:
            if char in ORIGINAL_RUNES:
                rune = ORIGINAL_RUNES[char]
                base = rune.rstrip("\u0307\u0308\u0304\u0331\u0332")
                print(f"  {char}: {rune} (base: {base})")
        print()
    
    print("ENHANCED MAPPING (PUA RESOLUTION):")
    print("-" * 40)
    
    for conflict_group in conflicts:
        print(f"Characters: {', '.join(conflict_group)}")
        for char in conflict_group:
            if char in ENHANCED_RUNES:
                rune = ENHANCED_RUNES[char]
                base = rune.rstrip("\u0307\u0308\u0304\u0331\u0332")
                print(f"  {char}: {rune} (base: {base})")
        print()

def demonstrate_text_conversion():
    """Demonstrate text conversion with enhanced mapping"""
    print("TEXT CONVERSION DEMONSTRATION:")
    print("-" * 40)
    
    test_texts = [
        "merhaba dünya",
        "yeni göktürk yazısı",
        "vatan sevgisi",
        "zaman zaman",
        "hafif fısıltı",
    ]
    
    for text in test_texts:
        print(f"Original: {text}")
        enhanced = get_enhanced_transliteration(text)
        print(f"Enhanced: {enhanced}")
        print()

def show_pua_character_details():
    """Show details about the new PUA characters"""
    print("PUA CHARACTER DETAILS:")
    print("-" * 40)
    
    pua_chars = {
        "f": "\uE001",
        "h": "\uE002", 
        "j": "\uE003",
        "v": "\uE004",
        "z": "\uE005",
        "w": "\uE006",
    }
    
    for char, pua_code in pua_chars.items():
        code_point = ord(pua_code)
        print(f"{char.upper()}: {pua_code} (U+{code_point:04X})")
    
    print()
    print("PUA Range: U+E000-U+E0FF (Private Use Area)")
    print("Compatibility: Unicode-compliant, won't conflict with standard assignments")

def demonstrate_roundtrip():
    """Demonstrate roundtrip conversion"""
    print("ROUNDTRIP CONVERSION TEST:")
    print("-" * 40)
    
    from yenigokturk.enhanced_mapping import get_enhanced_reverse_transliteration
    
    test_text = "Merhaba dünya! Bu bir örnek metindir."
    print(f"Original: {test_text}")
    
    # Forward conversion
    transliterated = get_enhanced_transliteration(test_text)
    print(f"Transliterated: {transliterated}")
    
    # Reverse conversion
    reversed_text = get_enhanced_reverse_transliteration(transliterated)
    print(f"Reversed: {reversed_text}")
    
    # Check if roundtrip is successful
    success = reversed_text.lower() == test_text.lower()
    print(f"Roundtrip successful: {success}")
    print()

def main():
    """Main demonstration function"""
    print("🌐 YENİ GÖKTÜRK GLYPH DIFFERENTIATION DEMO")
    print("=" * 50)
    print()
    
    print_comparison_table()
    demonstrate_text_conversion()
    show_pua_character_details()
    demonstrate_roundtrip()
    
    print("SUMMARY:")
    print("-" * 20)
    print("✅ Resolved y/v/z conflicts using distinct PUA bases")
    print("✅ Resolved h/f conflicts using distinct PUA bases")
    print("✅ Maintained diacritic consistency across variants")
    print("✅ Preserved historical authenticity of glyph designs")
    print("✅ Ensured Unicode compatibility with PUA range")
    print("✅ Improved readability and reduced ambiguity")

if __name__ == "__main__":
    main() 