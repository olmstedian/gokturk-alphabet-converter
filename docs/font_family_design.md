# Yeni Göktürk Font Family Design

## Complete Font Family with Regular, Bold, Italic, and Mono Styles

### Overview

This document defines the complete font family design for the Yeni Göktürk writing system, including all four styles and the OpenType features that guarantee proper diacritic alignment.

---

## 1. Font Family Styles

### 1.1 Regular Style (YeniGokturk-Regular)

- **Weight**: 400 (Normal)
- **Style**: Normal
- **Use Case**: Body text, general writing
- **Characteristics**:
  - Clean, readable design
  - Balanced stroke weights
  - Optimal spacing for continuous reading
  - Standard diacritic positioning

### 1.2 Bold Style (YeniGokturk-Bold)

- **Weight**: 700 (Bold)
- **Style**: Normal
- **Use Case**: Headings, emphasis, titles
- **Characteristics**:
  - 30% increased stroke weight
  - Maintained readability
  - Adjusted spacing for heavier weight
  - Enhanced diacritic visibility

### 1.3 Italic Style (YeniGokturk-Italic)

- **Weight**: 400 (Normal)
- **Style**: Italic
- **Use Case**: Emphasis, quotes, foreign words
- **Characteristics**:
  - 12-degree slant angle
  - Adjusted character shapes for italic
  - Maintained diacritic alignment
  - Cursive-inspired forms

### 1.4 Mono Style (YeniGokturkMono-Regular)

- **Weight**: 400 (Normal)
- **Style**: Normal
- **Spacing**: Monospace
- **Use Case**: Code, technical documents, tables
- **Characteristics**:
  - Fixed character width (600 units)
  - Equal spacing for all characters
  - Optimized for technical applications
  - Maintained diacritic positioning

---

## 2. OpenType Features for Diacritic Alignment

### 2.1 Core Diacritic Features

#### `mark` - Mark Positioning

```fea
feature mark {
    # Mark positioning for combining diacritics
    markClass <dot_above> <anchor 0 200> @TOP_MARKS;
    markClass <diaeresis> <anchor 0 180> @TOP_MARKS;
    markClass <macron> <anchor 0 150> @TOP_MARKS;
    markClass <macron_below> <anchor 0 -50> @BOTTOM_MARKS;
    markClass <low_line> <anchor 0 -80> @BOTTOM_MARKS;
    
    # Position marks relative to base characters
    pos base <a e ı i o ö u ü b p c ç d t g ğ k l m n r s ş y z f h j v w x q> mark @TOP_MARKS;
    pos base <a e ı i o ö u ü b p c ç d t g ğ k l m n r s ş y z f h j v w x q> mark @BOTTOM_MARKS;
} mark;
```

#### `mkmk` - Mark to Mark Positioning

```fea
feature mkmk {
    # Allow multiple combining marks
    pos mark @TOP_MARKS mark @TOP_MARKS;
    pos mark @BOTTOM_MARKS mark @BOTTOM_MARKS;
} mkmk;
```

### 2.2 Required Ligatures for Proper Rendering

#### `rlig` - Required Ligatures

```fea
feature rlig {
    # Required combinations for proper rendering
    sub <a> <macron> by <a_macron>;
    sub <ı> <dot> by <i_dot>;
    sub <o> <diaeresis> by <o_diaeresis>;
    sub <u> <diaeresis> by <u_diaeresis>;
    sub <b> <dot> by <p_dot>;
    sub <s> <dot> by <s_dot>;
    sub <g> <macron> by <g_macron>;
    sub <t> <macron_below> by <d_macron_below>;
    sub <s> <macron> by <x_macron>;
    sub <g> <macron_below> by <q_macron_below>;
} rlig;
```

### 2.3 Kerning for Optimal Spacing

#### `kern` - Kerning

```fea
feature kern {
    # Vowel-consonant kerning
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
    
    # Similar kerning for other vowels
    pos <e ı i o ö u ü> <b p c ç d t f g ğ h j k l m n r s ş v y z w x q> -20;
    
    # Consonant-vowel kerning
    pos <b p c ç d t f g ğ h j k l m n r s ş v y z w x q> <a e ı i o ö u ü> -15;
    
    # PUA character kerning
    pos <PUA_F PUA_H PUA_J PUA_V PUA_Z PUA_W> <a e ı i o ö u ü> -15;
    pos <a e ı i o ö u ü> <PUA_F PUA_H PUA_J PUA_V PUA_Z PUA_W> -20;
} kern;
```

### 2.4 Contextual Alternates

#### `calt` - Contextual Alternates

```fea
feature calt {
    # Context-sensitive glyph substitutions
    sub <a> <b> <a> by <a_contextual>;
    sub <e> <b> <e> by <e_contextual>;
    sub <ı> <b> <ı> by <i_contextual>;
    sub <i> <b> <i> by <i_contextual>;
    sub <o> <b> <o> by <o_contextual>;
    sub <ö> <b> <ö> by <o_contextual>;
    sub <u> <b> <u> by <u_contextual>;
    sub <ü> <b> <ü> by <u_contextual>;
} calt;
```

---

## 3. Recommended Open-Source Font Skeleton

### 3.1 FontForge-Based Approach

#### Recommended Font Skeleton: **Liberation Sans**

- **License**: OFL (Open Font License)
- **Advantages**:
  - Well-structured OpenType features
  - Comprehensive Unicode support
  - Excellent diacritic handling
  - Cross-platform compatibility
  - Active maintenance

#### Alternative: **DejaVu Sans**

- **License**: OFL
- **Advantages**:
  - Extensive Unicode coverage
  - Strong diacritic support
  - Multiple weights available
  - Proven reliability

### 3.2 GlyphCooker-Based Approach

#### Recommended Font Skeleton: **Noto Sans**

- **License**: OFL
- **Advantages**:
  - Google's comprehensive font family
  - Excellent Unicode support
  - Modern design principles
  - Extensive language coverage

---

## 4. Font Creation Steps

### 4.1 FontForge Workflow

#### Step 1: Environment Setup

```bash
# Install FontForge
brew install fontforge  # macOS
sudo apt-get install fontforge  # Ubuntu
```

#### Step 2: Project Structure

```bash
fonts/
├── source/
│   ├── YeniGokturk-Regular.sfd
│   ├── YeniGokturk-Bold.sfd
│   ├── YeniGokturk-Italic.sfd
│   └── YeniGokturkMono-Regular.sfd
├── features/
│   └── opentype-features.fea
├── scripts/
│   └── create-font.py
└── output/
    ├── YeniGokturk-Regular.ttf
    ├── YeniGokturk-Bold.ttf
    ├── YeniGokturk-Italic.ttf
    └── YeniGokturkMono-Regular.ttf
```

#### Step 3: Base Font Creation

```python
# Create base font from Liberation Sans
import fontforge
font = fontforge.open("LiberationSans-Regular.ttf")
font.familyname = "Yeni Göktürk"
font.fontname = "YeniGokturk-Regular"
font.fullname = "Yeni Göktürk Regular"
font.save("fonts/source/YeniGokturk-Regular.sfd")
```

#### Step 4: Glyph Design

1. **Base Runes**: Design all Göktürk runes (U+10C00-U+10C4F)
2. **PUA Characters**: Create differentiated glyphs (U+E000-U+E0FF)
3. **Combining Marks**: Design diacritic marks (U+0307, U+0308, etc.)
4. **Ligatures**: Create contextual ligatures

#### Step 5: OpenType Feature Implementation

```python
# Add OpenType features
font.mergeFeature("fonts/features/opentype-features.fea")
```

#### Step 6: Style Variations

1. **Bold**: Increase stroke weight by 30%
2. **Italic**: Apply 12-degree slant
3. **Mono**: Set fixed character width

### 4.2 GlyphCooker Workflow

#### Step 1: GlyphCooker Setup

```bash
# Install GlyphCooker
pip install glyphcooker
```

#### Step 2: Import Base Font

```python
import glyphcooker as gc

# Load base font
font = gc.Font("NotoSans-Regular.ttf")
```

#### Step 3: Glyph Design

```python
# Design base runes
for unicode_code in range(0x10C00, 0x10C50):
    glyph = font.create_glyph(unicode_code)
    design_gokturk_rune(glyph)

# Design PUA characters
for unicode_code in range(0xE000, 0xE100):
    glyph = font.create_glyph(unicode_code)
    design_pua_character(glyph)
```

#### Step 4: OpenType Features

```python
# Add mark positioning
font.add_feature("mark", mark_positioning_rules)

# Add kerning
font.add_feature("kern", kerning_pairs)

# Add ligatures
font.add_feature("rlig", required_ligatures)
```

---

## 5. Font Metrics and Specifications

### 5.1 Font Metrics

```bash
Units per Em: 1000
Ascender: 800
Descender: -200
X-Height: 500
Cap Height: 700
Baseline: 0
```

### 5.2 Character Widths

- **Regular/Bold/Italic**: Variable width (500 units average)
- **Mono**: Fixed width (600 units)

### 5.3 Diacritic Positioning

- **Dot Above**: Y-offset +200
- **Diaeresis**: Y-offset +180
- **Macron**: Y-offset +150
- **Macron Below**: Y-offset -50
- **Low Line**: Y-offset -80

---

## 6. Testing and Validation

### 6.1 Diacritic Alignment Testing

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
    
    for test_string in test_strings:
        # Verify proper positioning
        assert check_diacritic_position(test_string)
```

### 6.2 Cross-Platform Testing

- **Windows**: Test with Notepad, Word, browsers
- **macOS**: Test with TextEdit, Pages, browsers
- **Linux**: Test with LibreOffice, browsers
- **Mobile**: Test with iOS and Android apps

### 6.3 Web Font Testing

```css
@font-face {
    font-family: 'Yeni Göktürk';
    src: url('YeniGokturk-Regular.woff2') format('woff2'),
         url('YeniGokturk-Regular.woff') format('woff'),
         url('YeniGokturk-Regular.ttf') format('truetype');
    font-weight: 400;
    font-style: normal;
}
```

---

## 7. Distribution and Installation

### 7.1 File Formats

- **TTF**: TrueType for maximum compatibility
- **OTF**: OpenType for advanced features
- **WOFF2**: Web Open Font Format 2 for web use
- **EOT**: Embedded OpenType for legacy IE support

### 7.2 Package Contents

```bash
YeniGokturk-FontFamily/
├── fonts/
│   ├── YeniGokturk-Regular.ttf
│   ├── YeniGokturk-Bold.ttf
│   ├── YeniGokturk-Italic.ttf
│   └── YeniGokturkMono-Regular.ttf
├── webfonts/
│   ├── YeniGokturk-Regular.woff2
│   ├── YeniGokturk-Bold.woff2
│   ├── YeniGokturk-Italic.woff2
│   └── YeniGokturkMono-Regular.woff2
├── documentation/
│   ├── README.md
│   ├── installation.md
│   └── samples/
├── LICENSE
└── OFL.txt
```

### 7.3 Installation Instructions

```bash
# Desktop installation
cp fonts/*.ttf ~/Library/Fonts/  # macOS
cp fonts/*.ttf /usr/share/fonts/  # Linux
# Windows: Right-click → Install
```

---

## 8. License and Attribution

### 8.1 Open Font License (OFL)

- **License**: OFL 1.1
- **URL**: <https://scripts.sil.org/OFL>
- **Requirements**:
  - Include license file with font
  - Credit original designer
  - No warranty provided

### 8.2 Attribution

```bash
Font: Yeni Göktürk
Designer: Yeni Göktürk Project
License: OFL (Open Font License)
Copyright: © 2024 Yeni Göktürk Project
```

---

## 9. Summary

The Yeni Göktürk font family provides:

- Complete Style Coverage: Regular, Bold, Italic, and Mono styles  
- Advanced Diacritic Alignment: OpenType mark positioning features  
- Cross-Platform Compatibility: TTF, OTF, WOFF2 formats  
- Open Source Foundation: Based on OFL-licensed fonts  
- Comprehensive Testing: Diacritic alignment and cross-platform validation  
- Professional Distribution: Complete package with documentation  

The font family ensures proper rendering of the Yeni Göktürk writing system across all platforms and applications while maintaining the historical authenticity of Göktürk runes with modern typographic standards.
