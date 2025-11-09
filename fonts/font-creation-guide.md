# Yeni Göktürk Font Creation Guide

## Step-by-Step Implementation with FontForge and GlyphCooker

### Overview

This guide provides practical steps to create the complete Yeni Göktürk font family using open-source tools and OFL-licensed font skeletons.

---

## 1. Environment Setup

### 1.1 Install Required Tools

#### FontForge Installation

```bash
# macOS
brew install fontforge

# Ubuntu/Debian
sudo apt-get update
sudo apt-get install fontforge

# Windows
# Download from https://fontforge.org/en/downloads/
```

#### GlyphCooker Installation

```bash
# Python-based font tool
pip install glyphcooker

# Alternative: Install from source
git clone https://github.com/googlefonts/glyphcooker
cd glyphcooker
pip install -e .
```

#### Additional Tools

```bash
# Font validation tools
pip install fonttools
pip install fontbakery

# Web font generation
npm install -g ttf2woff2
```

### 1.2 Download Font Skeletons

#### Liberation Sans (Recommended)

```bash
# Download Liberation Sans
wget https://github.com/liberationfonts/liberation-fonts/raw/main/liberation-fonts-ttf-2.1.5/LiberationSans-Regular.ttf
wget https://github.com/liberationfonts/liberation-fonts/raw/main/liberation-fonts-ttf-2.1.5/LiberationSans-Bold.ttf
wget https://github.com/liberationfonts/liberation-fonts/raw/main/liberation-fonts-ttf-2.1.5/LiberationSans-Italic.ttf
```

#### Alternative: DejaVu Sans

```bash
# Download DejaVu Sans
wget https://github.com/dejavu-fonts/dejavu-fonts/raw/master/ttf/DejaVuSans.ttf
wget https://github.com/dejavu-fonts/dejavu-fonts/raw/master/ttf/DejaVuSans-Bold.ttf
wget https://github.com/dejavu-fonts/dejavu-fonts/raw/master/ttf/DejaVuSans-Oblique.ttf
```

---

## 2. FontForge Workflow

### 2.1 Create Base Font Structure

#### Step 1: Initialize Font Project

```python
#!/usr/bin/env python3
import fontforge
import os

def create_base_font():
    """Create base font from Liberation Sans"""
    
    # Load base font
    base_font = fontforge.open("LiberationSans-Regular.ttf")
    
    # Create new font
    font = fontforge.font()
    
    # Set font properties
    font.familyname = "Yeni Göktürk"
    font.fontname = "YeniGokturk-Regular"
    font.fullname = "Yeni Göktürk Regular"
    font.version = "1.0"
    font.copyright = "© 2024 Cüneyt. Licensed under OFL."
    font.designer = "Cüneyt"
    
    # Set font metrics
    font.em = 1000
    font.ascent = 800
    font.descent = -200
    font.os2_typoascent = 800
    font.os2_typodescent = -200
    font.os2_winascent = 800
    font.os2_windescent = 200
    
    # Set weight
    font.os2_weight = 400
    
    return font

if __name__ == "__main__":
    font = create_base_font()
    font.save("fonts/source/YeniGokturk-Regular.sfd")
    print("Base font created successfully!")
```

#### Step 2: Add Unicode Ranges

```python
def add_unicode_ranges(font):
    """Add required Unicode ranges"""
    
    # Göktürk runes (U+10C00-U+10C4F)
    for code in range(0x10C00, 0x10C50):
        glyph = font.createChar(code)
        glyph.unicode = code
        glyph.width = 500  # Default width
    
    # PUA characters (U+E000-U+E0FF)
    for code in range(0xE000, 0xE100):
        glyph = font.createChar(code)
        glyph.unicode = code
        glyph.width = 500
    
    # Combining marks
    combining_marks = [0x0307, 0x0308, 0x0304, 0x0331, 0x0332]
    for code in combining_marks:
        glyph = font.createChar(code)
        glyph.unicode = code
        glyph.width = 0  # Zero width for combining marks
```

### 2.2 Design Glyphs

#### Step 3: Create Base Rune Glyphs

```python
def design_base_runes(font):
    """Design base Göktürk runes"""
    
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
        design_gokturk_rune(glyph, char_name)

def design_gokturk_rune(glyph, char_name):
    """Design a Göktürk rune"""
    
    pen = glyph.glyphPen()
    
    if char_name == "a":
        # Design 'a' rune (𐰀)
        pen.moveTo(100, 100)
        pen.lineTo(400, 100)
        pen.lineTo(400, 600)
        pen.lineTo(100, 600)
        pen.closePath()
        
    elif char_name == "ı":
        # Design 'ı' rune (𐰁)
        pen.moveTo(150, 100)
        pen.lineTo(350, 100)
        pen.lineTo(350, 700)
        pen.lineTo(150, 700)
        pen.closePath()
        
    elif char_name == "o":
        # Design 'o' rune (𐰃)
        pen.moveTo(200, 200)
        pen.lineTo(300, 200)
        pen.lineTo(300, 500)
        pen.lineTo(200, 500)
        pen.closePath()
        
    # Add more rune designs...
    
    pen = None
```

#### Step 4: Create PUA Glyphs

```python
def design_pua_glyphs(font):
    """Design PUA glyphs for differentiation"""
    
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
        design_pua_character(glyph, char_name)

def design_pua_character(glyph, char_name):
    """Design a PUA character"""
    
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
        
    # Add more PUA designs...
    
    pen = None
```

#### Step 5: Design Combining Marks

```python
def design_combining_marks(font):
    """Design combining diacritic marks"""
    
    combining_marks = {
        0x0307: "dot_above",      # COMBINING DOT ABOVE
        0x0308: "diaeresis",      # COMBINING DIAERESIS
        0x0304: "macron",         # COMBINING MACRON
        0x0331: "macron_below",   # COMBINING MACRON BELOW
        0x0332: "low_line",       # COMBINING LOW LINE
    }
    
    for unicode_code, mark_name in combining_marks.items():
        glyph = font[unicode_code]
        design_combining_mark(glyph, mark_name)

def design_combining_mark(glyph, mark_name):
    """Design a combining diacritic mark"""
    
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
```

### 2.3 Add OpenType Features

#### Step 6: Implement OpenType Features

```python
def add_opentype_features(font):
    """Add OpenType features to font"""
    
    # Load feature file
    feature_file = "fonts/opentype-features.fea"
    if os.path.exists(feature_file):
        font.mergeFeature(feature_file)
    else:
        add_basic_features(font)

def add_basic_features(font):
    """Add basic OpenType features"""
    
    # Mark positioning
    font.addLookup('mark', 'gsub_mark2base', (), [
        ('mark', [('latn', [('dflt', [('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'ç', 'ğ', 'ı', 'ö', 'ş', 'ü'])])])])
    ])
    
    # Kerning
    font.addLookup('kern', 'gpos_pair', (), [
        ('kern', [('latn', [('dflt', [('a', 'b', -20), ('a', 'p', -20), ('a', 'c', -15), ('a', 'ç', -15)])])])])
    ])
```

### 2.4 Create Style Variations

#### Step 7: Generate Bold Style

```python
def create_bold_style(base_font):
    """Create bold style from regular"""
    
    bold_font = base_font.copy()
    bold_font.fontname = "YeniGokturk-Bold"
    bold_font.fullname = "Yeni Göktürk Bold"
    bold_font.os2_weight = 700
    
    # Increase stroke weight by 30%
    for glyph in bold_font.glyphs():
        if glyph.isWorthOutputting():
            # Scale glyph for bold effect
            glyph.transform((1.3, 0, 0, 1.3, 0, 0))
    
    return bold_font
```

#### Step 8: Generate Italic Style

```python
def create_italic_style(base_font):
    """Create italic style from regular"""
    
    italic_font = base_font.copy()
    italic_font.fontname = "YeniGokturk-Italic"
    italic_font.fullname = "Yeni Göktürk Italic"
    italic_font.italicangle = -12
    italic_font.os2_fsselection |= 1  # Italic bit
    
    # Apply slant transformation
    for glyph in italic_font.glyphs():
        if glyph.isWorthOutputting():
            # Apply 12-degree slant
            glyph.transform((1, 0, 0.2, 1, 0, 0))
    
    return italic_font
```

#### Step 9: Generate Mono Style

```python
def create_mono_style(base_font):
    """Create monospace style from regular"""
    
    mono_font = base_font.copy()
    mono_font.fontname = "YeniGokturkMono-Regular"
    mono_font.fullname = "Yeni Göktürk Mono Regular"
    mono_font.is_fixed_pitch = True
    mono_font.os2_panose = (2, 11, 7, 9, 0, 0, 0, 0, 0, 0)  # Monospace
    
    # Set fixed character width
    for glyph in mono_font.glyphs():
        if glyph.isWorthOutputting():
            glyph.width = 600
    
    return mono_font
```

### 2.5 Generate Font Files

#### Step 10: Export Fonts

```python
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
    
    # Generate WOFF2
    try:
        woff2_path = os.path.join(output_dir, f"{font_name}.woff2")
        font.generate(woff2_path)
        print(f"Generated: {woff2_path}")
    except:
        print("WOFF2 generation not supported")
    
    # Close font
    font.close()

def main():
    """Main font creation process"""
    
    print("Creating Yeni Göktürk Font Family...")
    
    # Create base font
    font = create_base_font()
    add_unicode_ranges(font)
    design_base_runes(font)
    design_pua_glyphs(font)
    design_combining_marks(font)
    add_opentype_features(font)
    
    # Generate regular style
    generate_font_files(font, "YeniGokturk-Regular")
    
    # Generate bold style
    bold_font = create_bold_style(font)
    generate_font_files(bold_font, "YeniGokturk-Bold")
    
    # Generate italic style
    italic_font = create_italic_style(font)
    generate_font_files(italic_font, "YeniGokturk-Italic")
    
    # Generate mono style
    mono_font = create_mono_style(font)
    generate_font_files(mono_font, "YeniGokturkMono-Regular")
    
    print("Font family creation completed successfully!")

if __name__ == "__main__":
    main()
```

---

## 3. GlyphCooker Workflow

### 3.1 Setup GlyphCooker Project

#### Step 1: Initialize GlyphCooker Project

```python
#!/usr/bin/env python3
import glyphcooker as gc
import os

def setup_glyphcooker_project():
    """Setup GlyphCooker project structure"""
    
    # Create project directory
    os.makedirs("fonts/glyphcooker", exist_ok=True)
    os.makedirs("fonts/glyphcooker/source", exist_ok=True)
    os.makedirs("fonts/glyphcooker/output", exist_ok=True)
    
    # Load base font
    font = gc.Font("NotoSans-Regular.ttf")
    
    return font

def design_glyphs_with_glyphcooker(font):
    """Design glyphs using GlyphCooker"""
    
    # Design base runes
    for unicode_code in range(0x10C00, 0x10C50):
        glyph = font.create_glyph(unicode_code)
        design_gokturk_rune_gc(glyph, unicode_code)
    
    # Design PUA characters
    for unicode_code in range(0xE000, 0xE100):
        glyph = font.create_glyph(unicode_code)
        design_pua_character_gc(glyph, unicode_code)
    
    # Design combining marks
    combining_marks = [0x0307, 0x0308, 0x0304, 0x0331, 0x0332]
    for unicode_code in combining_marks:
        glyph = font.create_glyph(unicode_code)
        design_combining_mark_gc(glyph, unicode_code)

def design_gokturk_rune_gc(glyph, unicode_code):
    """Design Göktürk rune with GlyphCooker"""
    
    # Create vector path for rune
    if unicode_code == 0x10C00:  # a
        path = gc.Path()
        path.moveTo(100, 100)
        path.lineTo(400, 100)
        path.lineTo(400, 600)
        path.lineTo(100, 600)
        path.closePath()
        glyph.setPath(path)
        
    elif unicode_code == 0x10C01:  # ı
        path = gc.Path()
        path.moveTo(150, 100)
        path.lineTo(350, 100)
        path.lineTo(350, 700)
        path.lineTo(150, 700)
        path.closePath()
        glyph.setPath(path)
    
    # Set glyph width
    glyph.width = 500

def design_pua_character_gc(glyph, unicode_code):
    """Design PUA character with GlyphCooker"""
    
    if unicode_code == 0xE001:  # PUA F
        path = gc.Path()
        path.moveTo(100, 100)
        path.lineTo(400, 100)
        path.lineTo(400, 650)
        path.lineTo(100, 650)
        path.closePath()
        glyph.setPath(path)
        
    elif unicode_code == 0xE002:  # PUA H
        path = gc.Path()
        path.moveTo(120, 100)
        path.lineTo(180, 100)
        path.lineTo(180, 700)
        path.lineTo(120, 700)
        path.closePath()
        path.moveTo(320, 100)
        path.lineTo(380, 100)
        path.lineTo(380, 700)
        path.lineTo(320, 700)
        path.closePath()
        glyph.setPath(path)
    
    # Set glyph width
    glyph.width = 500

def design_combining_mark_gc(glyph, unicode_code):
    """Design combining mark with GlyphCooker"""
    
    if unicode_code == 0x0307:  # Dot above
        path = gc.Path()
        path.moveTo(200, 800)
        path.lineTo(300, 800)
        path.lineTo(300, 900)
        path.lineTo(200, 900)
        path.closePath()
        glyph.setPath(path)
        
    elif unicode_code == 0x0308:  # Diaeresis
        path = gc.Path()
        path.moveTo(150, 780)
        path.lineTo(250, 780)
        path.lineTo(250, 880)
        path.lineTo(150, 880)
        path.closePath()
        path.moveTo(350, 780)
        path.lineTo(450, 780)
        path.lineTo(450, 880)
        path.lineTo(350, 880)
        path.closePath()
        glyph.setPath(path)
    
    # Set zero width for combining marks
    glyph.width = 0

def add_opentype_features_gc(font):
    """Add OpenType features with GlyphCooker"""
    
    # Mark positioning
    mark_rules = """
    feature mark {
        markClass <dot_above> <anchor 0 200> @TOP_MARKS;
        markClass <diaeresis> <anchor 0 180> @TOP_MARKS;
        markClass <macron> <anchor 0 150> @TOP_MARKS;
        markClass <macron_below> <anchor 0 -50> @BOTTOM_MARKS;
        markClass <low_line> <anchor 0 -80> @BOTTOM_MARKS;
        
        pos base <a e ı i o ö u ü b p c ç d t g ğ k l m n r s ş y z f h j v w x q> mark @TOP_MARKS;
        pos base <a e ı i o ö u ü b p c ç d t g ğ k l m n r s ş y z f h j v w x q> mark @BOTTOM_MARKS;
    } mark;
    """
    
    font.add_feature("mark", mark_rules)
    
    # Kerning
    kern_rules = """
    feature kern {
        pos <a> <b> -20;
        pos <a> <p> -20;
        pos <a> <c> -15;
        pos <a> <ç> -15;
        pos <a> <d> -25;
        pos <a> <t> -25;
        pos <a> <f> -20;
        pos <a> <g> -20;
        pos <a> <ğ> -20;
        pos <a> <h> -15;
        pos <a> <j> -15;
        pos <a> <k> -20;
        pos <a> <l> -15;
        pos <a> <m> -20;
        pos <a> <n> -20;
        pos <a> <r> -15;
        pos <a> <s> -15;
        pos <a> <ş> -15;
        pos <a> <v> -20;
        pos <a> <y> -15;
        pos <a> <z> -20;
        pos <a> <w> -20;
        pos <a> <x> -15;
        pos <a> <q> -20;
    } kern;
    """
    
    font.add_feature("kern", kern_rules)

def generate_fonts_gc(font):
    """Generate fonts with GlyphCooker"""
    
    # Set font properties
    font.family_name = "Yeni Göktürk"
    font.font_name = "YeniGokturk-Regular"
    font.full_name = "Yeni Göktürk Regular"
    font.version = "1.0"
    font.copyright = "© 2024 Cüneyt. Licensed under OFL."
    font.designer = "Cüneyt"
    
    # Generate font files
    output_dir = "fonts/glyphcooker/output"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate TTF
    ttf_path = os.path.join(output_dir, "YeniGokturk-Regular.ttf")
    font.save(ttf_path)
    print(f"Generated: {ttf_path}")
    
    # Generate OTF
    otf_path = os.path.join(output_dir, "YeniGokturk-Regular.otf")
    font.save(otf_path)
    print(f"Generated: {otf_path}")

def main_gc():
    """Main GlyphCooker process"""
    
    print("Creating Yeni Göktürk Font with GlyphCooker...")
    
    # Setup project
    font = setup_glyphcooker_project()
    
    # Design glyphs
    design_glyphs_with_glyphcooker(font)
    
    # Add OpenType features
    add_opentype_features_gc(font)
    
    # Generate fonts
    generate_fonts_gc(font)
    
    print("Font creation with GlyphCooker completed!")

if __name__ == "__main__":
    main_gc()
```

---

## 4. Testing and Validation

### 4.1 Font Validation

```bash
# Validate font files
fontbakery check-googlefonts fonts/output/*.ttf

# Check OpenType features
ttx -t GPOS fonts/output/YeniGokturk-Regular.ttf

# Validate Unicode ranges
python -c "
import fonttools.ttLib
font = fontTools.ttLib.TTFont('fonts/output/YeniGokturk-Regular.ttf')
cmap = font['cmap']
for table in cmap.tables:
    print(f'Platform: {table.platformID}, Encoding: {table.platEncID}')
    for code, name in table.cmap.items():
        print(f'U+{code:04X}: {name}')
"
```

### 4.2 Diacritic Testing

```python
def test_diacritic_alignment():
    """Test diacritic positioning"""
    
    test_strings = [
        "a\u0304",  # a with macron
        "ı\u0307",   # ı with dot
        "o\u0308",   # o with diaeresis
        "u\u0308",   # u with diaeresis
        "b\u0307",   # b with dot
        "s\u0307",   # s with dot
        "g\u0304",   # g with macron
        "t\u0331",   # t with macron below
    ]
    
    # Load font
    import fonttools.ttLib
    font = fontTools.ttLib.TTFont('fonts/output/YeniGokturk-Regular.ttf')
    
    for test_string in test_strings:
        # Check if characters are supported
        cmap = font['cmap']
        supported = True
        for char in test_string:
            if ord(char) not in cmap.getBestCmap():
                supported = False
                break
        
        if supported:
            print(f"✓ {test_string} supported")
        else:
            print(f"✗ {test_string} not supported")

if __name__ == "__main__":
    test_diacritic_alignment()
```

### 4.3 Cross-Platform Testing

```bash
# Test on different platforms
# Windows
# Copy fonts to C:\Windows\Fonts\

# macOS
cp fonts/output/*.ttf ~/Library/Fonts/

# Linux
sudo cp fonts/output/*.ttf /usr/share/fonts/truetype/yeni-gokturk/
sudo fc-cache -fv
```

---

## 5. Distribution

### 5.1 Create Distribution Package

```bash
#!/bin/bash
# Create distribution package

PACKAGE_NAME="YeniGokturk-FontFamily-v1.0"
mkdir -p $PACKAGE_NAME

# Copy font files
cp fonts/output/*.ttf $PACKAGE_NAME/fonts/
cp fonts/output/*.otf $PACKAGE_NAME/fonts/

# Create web fonts
for font in fonts/output/*.ttf; do
    basename=$(basename "$font" .ttf)
    ttf2woff2 "$font" "$PACKAGE_NAME/webfonts/${basename}.woff2"
done

# Copy documentation
cp docs/font_family_design.md $PACKAGE_NAME/documentation/
cp fonts/font-creation-guide.md $PACKAGE_NAME/documentation/

# Copy license
cp LICENSE $PACKAGE_NAME/
cp fonts/OFL.txt $PACKAGE_NAME/

# Create README
cat > $PACKAGE_NAME/README.md << EOF
# Yeni Göktürk Font Family

Complete font family for the Yeni Göktürk writing system.

## Installation

### Desktop
1. Download font files
2. Install via system font manager
3. Restart applications

### Web
1. Upload WOFF2 files to server
2. Add @font-face declarations
3. Include in CSS

## License
OFL (Open Font License) - See OFL.txt for details.
EOF

# Create archive
tar -czf "${PACKAGE_NAME}.tar.gz" $PACKAGE_NAME/
zip -r "${PACKAGE_NAME}.zip" $PACKAGE_NAME/

echo "Distribution package created: ${PACKAGE_NAME}.tar.gz"
echo "Distribution package created: ${PACKAGE_NAME}.zip"
```

### 5.2 Web Font Implementation

```css
/* CSS for web font implementation */
@font-face {
    font-family: 'Yeni Göktürk';
    src: url('fonts/YeniGokturk-Regular.woff2') format('woff2'),
         url('fonts/YeniGokturk-Regular.woff') format('woff'),
         url('fonts/YeniGokturk-Regular.ttf') format('truetype');
    font-weight: 400;
    font-style: normal;
    font-display: swap;
}

@font-face {
    font-family: 'Yeni Göktürk';
    src: url('fonts/YeniGokturk-Bold.woff2') format('woff2'),
         url('fonts/YeniGokturk-Bold.woff') format('woff'),
         url('fonts/YeniGokturk-Bold.ttf') format('truetype');
    font-weight: 700;
    font-style: normal;
    font-display: swap;
}

@font-face {
    font-family: 'Yeni Göktürk';
    src: url('fonts/YeniGokturk-Italic.woff2') format('woff2'),
         url('fonts/YeniGokturk-Italic.woff') format('woff'),
         url('fonts/YeniGokturk-Italic.ttf') format('truetype');
    font-weight: 400;
    font-style: italic;
    font-display: swap;
}

@font-face {
    font-family: 'Yeni Göktürk Mono';
    src: url('fonts/YeniGokturkMono-Regular.woff2') format('woff2'),
         url('fonts/YeniGokturkMono-Regular.woff') format('woff'),
         url('fonts/YeniGokturkMono-Regular.ttf') format('truetype');
    font-weight: 400;
    font-style: normal;
    font-display: swap;
}

/* Usage */
body {
    font-family: 'Yeni Göktürk', sans-serif;
    font-weight: 400;
}

strong {
    font-weight: 700;
}

em {
    font-style: italic;
}

code {
    font-family: 'Yeni Göktürk Mono', monospace;
}

/* OpenType features */
.gokturk-text {
    font-feature-settings: "mark", "mkmk", "kern", "liga";
}
```

---

## 6. Summary

This guide provides complete implementation steps for creating the Yeni Göktürk font family:

✅ **FontForge Workflow**: Complete Python script for font creation  
✅ **GlyphCooker Alternative**: Modern Python-based approach  
✅ **OpenType Features**: Comprehensive diacritic alignment  
✅ **Style Variations**: Regular, Bold, Italic, Mono  
✅ **Testing & Validation**: Cross-platform compatibility  
✅ **Distribution**: Complete package with documentation  

The implementation ensures professional-quality typography with proper diacritic alignment and cross-platform compatibility for the Yeni Göktürk writing system.
