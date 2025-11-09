#!/usr/bin/env python3
"""
FontForge Script for Yeni Göktürk Font Family
Creates Regular, Bold, Italic, and Mono styles with OpenType features
Version: 1.0
Author: Cüneyt
License: OFL
"""

import fontforge
import os

def create_font_family():
    """Create the complete Yeni Göktürk font family"""
    
    # Font family information
    family_name = "Yeni Göktürk"
    version = "1.0"
    designer = "Cüneyt"
    copyright_text = "© 2024 Cüneyt. Licensed under OFL."
    
    # Unicode ranges
    gokturk_range = (0x10C00, 0x10C4F)  # Old Turkic
    pua_range = (0xE000, 0xE0FF)        # Private Use Area
    combining_marks = [0x0307, 0x0308, 0x0304, 0x0331, 0x0332]  # Diacritics
    
    # Create font styles
    styles = [
        {"name": "YeniGokturk-Regular", "weight": 400, "style": "normal"},
        {"name": "YeniGokturk-Bold", "weight": 700, "style": "normal"},
        {"name": "YeniGokturk-Italic", "weight": 400, "style": "italic"},
        {"name": "YeniGokturkMono-Regular", "weight": 400, "style": "normal", "mono": True}
    ]
    
    for style in styles:
        create_font_style(style, family_name, version, designer, copyright_text,
                         gokturk_range, pua_range, combining_marks)

def create_font_style(style_info, family_name, version, designer, copyright_text,
                     gokturk_range, pua_range, combining_marks):
    """Create a single font style"""
    
    # Create new font
    font = fontforge.font()
    
    # Set font properties
    font.familyname = family_name
    font.fontname = style_info["name"]
    font.fullname = style_info["name"]
    font.version = version
    font.copyright = copyright_text
    font.designer = designer
    
    # Set font metrics
    font.em = 1000
    font.ascent = 800
    font.descent = -200
    font.os2_typoascent = 800
    font.os2_typodescent = -200
    font.os2_winascent = 800
    font.os2_windescent = 200
    
    # Set weight and style
    font.os2_weight = style_info["weight"]
    if style_info["style"] == "italic":
        font.italicangle = -12
        font.os2_fsselection |= 1  # Italic bit
    
    # Set monospace if needed
    if style_info.get("mono", False):
        font.is_fixed_pitch = True
        font.os2_panose = (2, 11, 7, 9, 0, 0, 0, 0, 0, 0)  # Monospace
    
    # Add Unicode ranges
    add_unicode_ranges(font, gokturk_range, pua_range, combining_marks)
    
    # Create glyphs
    create_base_glyphs(font, style_info)
    create_pua_glyphs(font, style_info)
    create_combining_marks(font, style_info)
    create_ligatures(font, style_info)
    
    # Add OpenType features
    add_opentype_features(font)
    
    # Generate font files
    generate_font_files(font, style_info["name"])

def add_unicode_ranges(font, gokturk_range, pua_range, combining_marks):
    """Add Unicode ranges to font"""
    
    # Add Göktürk runes
    for code in range(gokturk_range[0], gokturk_range[1] + 1):
        glyph = font.createChar(code)
        glyph.unicode = code
    
    # Add PUA characters
    for code in range(pua_range[0], pua_range[1] + 1):
        glyph = font.createChar(code)
        glyph.unicode = code
    
    # Add combining marks
    for code in combining_marks:
        glyph = font.createChar(code)
        glyph.unicode = code

def create_base_glyphs(font, style_info):
    """Create base Göktürk glyphs"""
    
    # Base rune mappings
    base_runes = {
        0x10C00: "a",  # 𐰀
        0x10C01: "ı",  # 𐰁
        0x10C03: "o",  # 𐰃
        0x10C04: "u",  # 𐰄
        0x10C02: "b",  # 𐰂
        0x10C32: "ç",  # 𐰲
        0x10C13: "d",  # 𐰓
        0x10C06: "g",  # 𐰆
        0x10C1A: "k",  # 𐰚
        0x10C0B: "l",  # 𐰋
        0x10C22: "m",  # 𐰢
        0x10C23: "n",  # 𐰣
        0x10C3C: "r",  # 𐰼
        0x10C3D: "s",  # 𐰽
        0x10C16: "y",  # 𐰖
    }
    
    for unicode_code, char_name in base_runes.items():
        glyph = font[unicode_code]
        design_glyph(glyph, char_name, style_info)

def create_pua_glyphs(font, style_info):
    """Create PUA glyphs for differentiation"""
    
    pua_glyphs = {
        0xE001: "f",  # PUA F
        0xE002: "h",  # PUA H
        0xE003: "j",  # PUA J
        0xE004: "v",  # PUA V
        0xE005: "z",  # PUA Z
        0xE006: "w",  # PUA W
    }
    
    for unicode_code, char_name in pua_glyphs.items():
        glyph = font[unicode_code]
        design_pua_glyph(glyph, char_name, style_info)

def create_combining_marks(font, style_info):
    """Create combining diacritic marks"""
    
    combining_marks = {
        0x0307: "dot_above",      # COMBINING DOT ABOVE
        0x0308: "diaeresis",      # COMBINING DIAERESIS
        0x0304: "macron",         # COMBINING MACRON
        0x0331: "macron_below",   # COMBINING MACRON BELOW
        0x0332: "low_line",       # COMBINING LOW LINE
    }
    
    for unicode_code, mark_name in combining_marks.items():
        glyph = font[unicode_code]
        design_combining_mark(glyph, mark_name, style_info)

def create_ligatures(font, style_info):
    """Create ligature glyphs"""
    
    ligatures = [
        "merhaba_lig",
        "dunya_lig", 
        "gokturk_lig",
        "yeni_lig",
        "turk_lig",
        "ab_lig",
        "eb_lig",
        "ib_lig",
        "ob_lig",
        "ub_lig",
    ]
    
    for lig_name in ligatures:
        glyph = font.createChar(-1, lig_name)
        design_ligature(glyph, lig_name, style_info)

def design_glyph(glyph, char_name, style_info):
    """Design a base glyph"""
    
    # Set glyph width
    if style_info.get("mono", False):
        glyph.width = 600
    else:
        glyph.width = 500
    
    # Create basic shape (simplified for demonstration)
    # In a real implementation, this would use proper vector paths
    
    # Example: Create a simple rectangular shape
    pen = glyph.glyphPen()
    
    if char_name == "a":
        # Design 'a' rune
        pen.moveTo(100, 100)
        pen.lineTo(400, 100)
        pen.lineTo(400, 600)
        pen.lineTo(100, 600)
        pen.closePath()
    elif char_name == "ı":
        # Design 'ı' rune
        pen.moveTo(150, 100)
        pen.lineTo(350, 100)
        pen.lineTo(350, 700)
        pen.lineTo(150, 700)
        pen.closePath()
    # Add more glyph designs as needed
    
    pen = None

def design_pua_glyph(glyph, char_name, style_info):
    """Design a PUA glyph"""
    
    # Set glyph width
    if style_info.get("mono", False):
        glyph.width = 600
    else:
        glyph.width = 500
    
    # Create PUA glyph design
    pen = glyph.glyphPen()
    
    if char_name == "f":
        # Design PUA F
        pen.moveTo(100, 100)
        pen.lineTo(400, 100)
        pen.lineTo(400, 650)
        pen.lineTo(100, 650)
        pen.closePath()
    elif char_name == "h":
        # Design PUA H
        pen.moveTo(120, 100)
        pen.lineTo(180, 100)
        pen.lineTo(180, 700)
        pen.lineTo(120, 700)
        pen.closePath()
        pen.moveTo(320, 100)
        pen.lineTo(380, 100)
        pen.lineTo(380, 700)
        pen.lineTo(320, 700)
        pen.closePath()
    # Add more PUA glyph designs
    
    pen = None

def design_combining_mark(glyph, mark_name, style_info):
    """Design a combining diacritic mark"""
    
    # Set glyph width to 0 for combining marks
    glyph.width = 0
    
    pen = glyph.glyphPen()
    
    if mark_name == "dot_above":
        # Design dot above
        pen.moveTo(200, 800)
        pen.lineTo(300, 800)
        pen.lineTo(300, 900)
        pen.lineTo(200, 900)
        pen.closePath()
    elif mark_name == "diaeresis":
        # Design diaeresis
        pen.moveTo(150, 780)
        pen.lineTo(250, 780)
        pen.lineTo(250, 880)
        pen.lineTo(150, 880)
        pen.closePath()
        pen.moveTo(350, 780)
        pen.lineTo(450, 780)
        pen.lineTo(450, 880)
        pen.lineTo(350, 880)
        pen.closePath()
    elif mark_name == "macron":
        # Design macron
        pen.moveTo(100, 750)
        pen.lineTo(400, 750)
        pen.lineTo(400, 800)
        pen.lineTo(100, 800)
        pen.closePath()
    elif mark_name == "macron_below":
        # Design macron below
        pen.moveTo(100, -50)
        pen.lineTo(400, -50)
        pen.lineTo(400, 0)
        pen.lineTo(100, 0)
        pen.closePath()
    elif mark_name == "low_line":
        # Design low line
        pen.moveTo(100, -80)
        pen.lineTo(400, -80)
        pen.lineTo(400, -30)
        pen.lineTo(100, -30)
        pen.closePath()
    
    pen = None

def design_ligature(glyph, lig_name, style_info):
    """Design a ligature glyph"""
    
    # Set glyph width
    if style_info.get("mono", False):
        glyph.width = 600
    else:
        glyph.width = 500
    
    # Create ligature design
    pen = glyph.glyphPen()
    
    if lig_name == "merhaba_lig":
        # Design merhaba ligature
        pen.moveTo(50, 100)
        pen.lineTo(450, 100)
        pen.lineTo(450, 600)
        pen.lineTo(50, 600)
        pen.closePath()
    elif lig_name == "dunya_lig":
        # Design dünya ligature
        pen.moveTo(100, 100)
        pen.lineTo(400, 100)
        pen.lineTo(400, 650)
        pen.lineTo(100, 650)
        pen.closePath()
    # Add more ligature designs
    
    pen = None

def add_opentype_features(font):
    """Add OpenType features to font"""
    
    # Load feature file
    feature_file = "fonts/opentype-features.fea"
    if os.path.exists(feature_file):
        font.mergeFeature(feature_file)
    
    # Add basic features manually if feature file not available
    add_basic_features(font)

def add_basic_features(font):
    """Add basic OpenType features"""
    
    # Mark positioning
    font.addLookup('mark', 'gsub_mark2base', (), [('mark', [('latn', [('dflt', [('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'ç', 'ğ', 'ı', 'ö', 'ş', 'ü'])])])])])
    
    # Kerning
    font.addLookup('kern', 'gpos_pair', (), [('kern', [('latn', [('dflt', [('a', 'b', -20), ('a', 'p', -20), ('a', 'c', -15), ('a', 'ç', -15)])])])])])

def generate_font_files(font, font_name):
    """Generate font files in multiple formats"""
    
    # Create output directory
    output_dir = "fonts/output"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate TTF
    ttf_path = os.path.join(output_dir, f"{font_name}.ttf")
    font.generate(ttf_path)
    print(f"Generated: {ttf_path}")
    
    # Generate OTF
    otf_path = os.path.join(output_dir, f"{font_name}.otf")
    font.generate(otf_path)
    print(f"Generated: {otf_path}")
    
    # Generate WOFF2 (if supported)
    try:
        woff2_path = os.path.join(output_dir, f"{font_name}.woff2")
        font.generate(woff2_path)
        print(f"Generated: {woff2_path}")
    except:
        print("WOFF2 generation not supported")
    
    # Close font
    font.close()

def main():
    """Main function"""
    print("Creating Yeni Göktürk Font Family...")
    
    try:
        create_font_family()
        print("Font family creation completed successfully!")
    except Exception as e:
        print(f"Error creating font family: {e}")

if __name__ == "__main__":
    main() 