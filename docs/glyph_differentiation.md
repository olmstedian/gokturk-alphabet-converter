# Yeni Göktürk Glyph Differentiation

## Problem Analysis

The original Yeni Göktürk mapping had several glyph conflicts where different Latin letters shared the same base rune:

### Original Conflicts

1. **y/v/z** all used base `𐰖` with different diacritics
2. **h/f** both used base `𐰴` with different diacritics  
3. **g/k** both used `𐰆` base (partially resolved)
4. **d/t** both used `𐰓` base (partially resolved)

## Solution: Private Use Area (PUA) Extensions

### PUA Range Allocation

- **Range**: U+E000-U+E0FF (256 characters)
- **Purpose**: Yeni Göktürk extensions and variants
- **Compatibility**: Unicode-compliant, won't conflict with standard assignments

### New PUA Base Characters

| Character | PUA Code | Base Rune | Description | Historical Origin |
|-----------|----------|-----------|-------------|-------------------|
| f | U+E001 | 𐰴 variant | Modified F-base | Orkhon F with stroke pattern |
| h | U+E002 | 𐰴 variant | Vertical H-base | Orkhon H with emphasis |
| j | U+E003 | 𐰖 variant | Hooked J-base | Orkhon Y with hook |
| v | U+E004 | 𐰖 variant | V-shaped base | Orkhon Y with V-modification |
| z | U+E005 | 𐰖 variant | Z-shaped base | Orkhon Y with Z-modification |
| w | U+E006 | 𐰖 variant | Double-V base | Orkhon Y with W-modification |

### Enhanced Character Mapping

```python
ENHANCED_RUNES = {
    # Vowels (unchanged - using standard Göktürk)
    "a": "𐰀",
    "e": "𐰀" + "\u0304",  # macron
    "ı": "𐰁", 
    "i": "𐰁" + "\u0307",  # dot
    "o": "𐰃",
    "ö": "𐰃" + "\u0308",  # diaeresis
    "u": "𐰄",
    "ü": "𐰄" + "\u0308",  # diaeresis
    
    # Consonants with differentiated bases
    "b": "𐰂",
    "p": "𐰂" + "\u0307",  # dot
    "c": "𐰲" + "\u0304",  # macron
    "ç": "𐰲",
    "d": "𐰓" + "\u0331",  # macron below
    "f": "\uE001" + "\u0307",  # PUA F + dot
    "g": "𐰆",
    "ğ": "𐰆" + "\u0304",  # macron
    "h": "\uE002",  # PUA H base
    "j": "\uE003" + "\u0308",  # PUA J + diaeresis
    "k": "𐰚",  # existing separate k
    "l": "𐰋",
    "m": "𐰢",
    "n": "𐰣",
    "r": "𐰼",
    "s": "𐰽",
    "ş": "𐰽" + "\u0307",  # dot
    "t": "𐰓",
    "v": "\uE004" + "\u0307",  # PUA V + dot
    "y": "𐰖",
    "z": "\uE005" + "\u0331",  # PUA Z + macron below
    
    # Additional characters
    "w": "\uE006" + "\u0304",  # PUA W + macron
    "x": "𐰽" + "\u0304",  # macron
    "q": "𐰆" + "\u0331",  # macron below
}
```

## Design Principles

### 1. Historical Authenticity

- All PUA bases derived from historical Orkhon variants
- Maintains visual consistency with standard Göktürk runes
- Preserves the angular, geometric aesthetic

### 2. Differentiation Strategy

- **Base Variation**: Different base shapes for similar sounds
- **Diacritic Consistency**: Same diacritic marks across variants
- **Visual Distinction**: Clear visual differences between characters

### 3. Typographic Considerations

- **Stroke Weight**: Consistent with standard Göktürk
- **Proportions**: Maintains x-height and baseline alignment
- **Spacing**: Compatible with existing diacritic positioning

## Implementation Benefits

### 1. Reduced Ambiguity

- **y/v/z**: Now have distinct base shapes
- **h/f**: Separate bases eliminate confusion
- **g/k**: Already differentiated with existing runes

### 2. Improved Readability

- **Context Independence**: Characters readable without context
- **Speed Recognition**: Faster visual processing
- **Error Reduction**: Fewer misreadings

### 3. Typographic Flexibility

- **Font Design**: Easier to create distinct glyphs
- **Scaling**: Better performance at small sizes
- **Rendering**: Improved display across platforms

## Font Implementation Guidelines

### OpenType Features Required

```opentype
# Required OpenType features for PUA support
feature pua {
    # PUA character substitutions
    sub \uE001 by PUA_F_base;
    sub \uE002 by PUA_H_base;
    sub \uE003 by PUA_J_base;
    sub \uE004 by PUA_V_base;
    sub \uE005 by PUA_Z_base;
    sub \uE006 by PUA_W_base;
}
```

### Unicode Normalization

- **NFC**: Pre-composed characters preferred
- **NFD**: Decomposed for editing
- **Compatibility**: Both forms supported

## Migration Strategy

### Phase 1: PUA Implementation

1. **Font Development**: Create PUA glyphs
2. **Testing**: Validate with sample texts
3. **Documentation**: Update user guides

### Phase 2: Standardization

1. **Community Feedback**: Gather user input
2. **Refinement**: Adjust based on usage
3. **Submission**: Consider Unicode proposal

### Phase 3: Adoption

1. **Software Support**: Update applications
2. **Keyboard Layouts**: Include PUA characters
3. **Educational Materials**: Update learning resources

## Technical Specifications

### PUA Character Properties

```unicode
# PUA Character Properties
U+E001; YENI_GOKTURK_F_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
U+E002; YENI_GOKTURK_H_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
U+E003; YENI_GOKTURK_J_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
U+E004; YENI_GOKTURK_V_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
U+E005; YENI_GOKTURK_Z_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
U+E006; YENI_GOKTURK_W_BASE; Lo; 0; L; ; ; ; ; ; ; ; ; ; ; ; ;
```

### SVG Glyph Specifications

```svg
<!-- Example: PUA F Base (U+E001) -->
<svg viewBox="0 0 1000 1000">
  <path d="M100,900 L300,100 L500,100 L700,900" 
        stroke="black" stroke-width="50" fill="none"/>
  <path d="M200,400 L800,400" 
        stroke="black" stroke-width="30" fill="none"/>
</svg>
```

## Testing and Validation

### Test Cases

1. **Round-trip Conversion**: Latin → Göktürk → Latin
2. **Mixed Text**: Numbers, punctuation, special characters
3. **Long Texts**: Extended passages for readability
4. **Font Rendering**: Different font sizes and weights

### Validation Criteria

- **Uniqueness**: Each character visually distinct
- **Consistency**: Diacritics align properly
- **Compatibility**: Works with existing systems
- **Performance**: No significant rendering delays

## Future Considerations

### Unicode Standardization

- **Proposal Preparation**: Document for Unicode submission
- **Community Support**: Gather endorsements
- **Technical Review**: Address committee feedback

### Extended Character Set

- **Additional PUA**: Space for future extensions
- **Ligatures**: Consider common character combinations
- **Stylistic Variants**: Alternative glyph forms

### Internationalization

- **Other Languages**: Adapt for non-Turkish use
- **Script Mixing**: Latin + Göktürk combinations
- **Input Methods**: Multi-language keyboard support
