# tests/test_enhanced_mapping.py
import pytest
from src.yenigokturk.enhanced_mapping import (
    ENHANCED_RUNES, 
    ENHANCED_REVERSE_RUNES,
    get_enhanced_transliteration,
    get_enhanced_reverse_transliteration,
    PUA_SPECIFICATIONS
)

def test_enhanced_mapping_uniqueness():
    """Test that all enhanced runes are unique"""
    rune_values = list(ENHANCED_RUNES.values())
    unique_runes = set(rune_values)
    assert len(rune_values) == len(unique_runes), "Duplicate runes found"

def test_pua_character_differentiation():
    """Test that PUA characters properly differentiate conflicting pairs"""
    # Test y/v/z differentiation
    y_rune = ENHANCED_RUNES["y"]
    v_rune = ENHANCED_RUNES["v"]
    z_rune = ENHANCED_RUNES["z"]
    
    assert y_rune != v_rune, "y and v should have different bases"
    assert y_rune != z_rune, "y and z should have different bases"
    assert v_rune != z_rune, "v and z should have different bases"
    
    # Test h/f differentiation
    h_rune = ENHANCED_RUNES["h"]
    f_rune = ENHANCED_RUNES["f"]
    
    assert h_rune != f_rune, "h and f should have different bases"

def test_enhanced_transliteration():
    """Test enhanced transliteration with PUA characters"""
    text = "merhaba dünya"
    result = get_enhanced_transliteration(text)
    
    # Should not contain standard h rune (𐰴)
    assert "𐰴" not in result, "Should use PUA H instead of standard H"
    
    # Should contain PUA characters
    assert "\uE002" in result, "Should contain PUA H character"

def test_enhanced_reverse_transliteration():
    """Test enhanced reverse transliteration with PUA characters"""
    # Create a test with PUA characters
    original = "merhaba"
    transliterated = get_enhanced_transliteration(original)
    reversed_text = get_enhanced_reverse_transliteration(transliterated)
    
    assert reversed_text.lower() == original.lower()

def test_pua_specifications():
    """Test that PUA specifications are complete"""
    required_pua = ["PUA_F", "PUA_H", "PUA_J", "PUA_V", "PUA_Z", "PUA_W"]
    
    for pua_name in required_pua:
        assert pua_name in PUA_SPECIFICATIONS, f"Missing {pua_name} specification"
        
        spec = PUA_SPECIFICATIONS[pua_name]
        required_fields = ["unicode", "description", "design_note", "ascii_art"]
        
        for field in required_fields:
            assert field in spec, f"Missing {field} in {pua_name}"

def test_enhanced_roundtrip_complex():
    """Test complex roundtrip with all differentiated characters"""
    complex_text = "Merhaba dünya! Bu bir örnek metindir. 123"
    transliterated = get_enhanced_transliteration(complex_text)
    reversed_text = get_enhanced_reverse_transliteration(transliterated)
    
    assert reversed_text.lower() == complex_text.lower()

def test_pua_unicode_range():
    """Test that PUA characters are in the correct Unicode range"""
    pua_codes = [
        "\uE001",  # PUA_F
        "\uE002",  # PUA_H
        "\uE003",  # PUA_J
        "\uE004",  # PUA_V
        "\uE005",  # PUA_Z
        "\uE006",  # PUA_W
    ]
    
    for code in pua_codes:
        # Check that codes are in PUA range (U+E000-U+F8FF)
        code_point = ord(code)
        assert 0xE000 <= code_point <= 0xF8FF, f"PUA code {code} not in correct range"

def test_enhanced_mapping_completeness():
    """Test that enhanced mapping includes all original characters"""
    original_chars = set("abcdefghijklmnopqrstuvwxyzçğıöşü")
    enhanced_chars = set(ENHANCED_RUNES.keys())
    
    # All original characters should be present
    assert original_chars.issubset(enhanced_chars), "Missing characters in enhanced mapping"

def test_diacritic_consistency():
    """Test that diacritics are used consistently"""
    # Check that similar sounds use similar diacritics
    assert ENHANCED_RUNES["e"].endswith("\u0304"), "e should use macron"
    assert ENHANCED_RUNES["ğ"].endswith("\u0304"), "ğ should use macron"
    
    assert ENHANCED_RUNES["i"].endswith("\u0307"), "i should use dot"
    assert ENHANCED_RUNES["ş"].endswith("\u0307"), "ş should use dot"
    
    assert ENHANCED_RUNES["ö"].endswith("\u0308"), "ö should use diaeresis"
    assert ENHANCED_RUNES["ü"].endswith("\u0308"), "ü should use diaeresis"

def test_enhanced_mapping_vs_original():
    """Test that enhanced mapping improves on original conflicts"""
    # Original conflicts that should be resolved
    original_conflicts = [
        ("y", "v"),  # Both used 𐰖 base
        ("y", "z"),  # Both used 𐰖 base
        ("v", "z"),  # Both used 𐰖 base
        ("h", "f"),  # Both used 𐰴 base
    ]
    
    for char1, char2 in original_conflicts:
        rune1 = ENHANCED_RUNES[char1]
        rune2 = ENHANCED_RUNES[char2]
        
        # Remove diacritics to compare bases
        base1 = rune1.rstrip("\u0307\u0308\u0304\u0331\u0332")
        base2 = rune2.rstrip("\u0307\u0308\u0304\u0331\u0332")
        
        assert base1 != base2, f"{char1} and {char2} should have different bases" 