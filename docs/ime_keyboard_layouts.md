# Yeni Göktürk IME Rules & Keyboard Layouts

## Overview

This document describes the implementation of **single-key diacritic insertion** for the Yeni Göktürk writing system, eliminating the need for "letter + modifier" combinations.

## Key Features

### Single-Key Diacritic Insertion

- **Automatic diacritics**: Type `e` → `𐰀\u0304` (a with macron)
- **No modifier keys**: No need for Alt, Ctrl, or special combinations
- **Context-aware**: Smart placement based on surrounding characters
- **PUA support**: Full support for Private Use Area characters

### Platform Support

- **PC**: Keyman keyboard layout with full Unicode support
- **Mobile**: Touch-optimized layout with gesture support
- **Cross-platform**: Consistent behavior across devices

## File Structure

```bash
keyboards/
├── yeni-gokturk.kmn          # Keyman keyboard layout
├── pc_layout.yaml            # PC layout specification
├── mobile_layout.json        # Mobile layout specification
└── README.md                 # Installation guide
```

## PC Keyboard Layout (Keyman)

### Installation

1. **Download Keyman Desktop**

   ```bash
   # Windows/macOS/Linux
   # Download from https://keyman.com/
   ```

2. **Install the keyboard**

   ```bash
   # Copy yeni-gokturk.kmn to Keyman directory
   # Enable in Keyman settings
   ```

3. **Switch to layout**
   - Use Alt+Shift or system keyboard switcher
   - Layout appears as "Yeni Göktürk"

### Key Mappings

#### Vowels (Automatic Diacritics)

| Latin | Göktürk | Description |
|-------|---------|-------------|
| `a` | `𐰀` | Base a |
| `e` | `𐰀\u0304` | a with macron |
| `ı` | `𐰁` | Base ı |
| `i` | `𐰁\u0307` | ı with dot |
| `o` | `𐰃` | Base o |
| `ö` | `𐰃\u0308` | o with diaeresis |
| `u` | `𐰄` | Base u |
| `ü` | `𐰄\u0308` | u with diaeresis |

#### Consonants (Differentiated Bases)

| Latin | Göktürk | Description |
|-------|---------|-------------|
| `b` | `𐰂` | Base b |
| `p` | `𐰂\u0307` | b with dot |
| `c` | `𐰲\u0304` | ç with macron |
| `ç` | `𐰲` | Base ç |
| `d` | `𐰓\u0331` | t with macron below |
| `f` | `\uE001\u0307` | PUA F with dot |
| `g` | `𐰆` | Base g |
| `ğ` | `𐰆\u0304` | g with macron |
| `h` | `\uE002` | PUA H |
| `j` | `\uE003\u0308` | PUA J with diaeresis |
| `k` | `𐰚` | Base k |
| `l` | `𐰋` | Base l |
| `m` | `𐰢` | Base m |
| `n` | `𐰣` | Base n |
| `r` | `𐰼` | Base r |
| `s` | `𐰽` | Base s |
| `ş` | `𐰽\u0307` | s with dot |
| `t` | `𐰓` | Base t |
| `v` | `\uE004\u0307` | PUA V with dot |
| `y` | `𐰖` | Base y |
| `z` | `\uE005\u0331` | PUA Z with macron below |

### Context-Sensitive Rules

#### Common Turkish Words

```keyman
'merhaba' > &RUNE_M &RUNE_A &RUNE_R &PUA_H &RUNE_A &RUNE_B &RUNE_A
'dünya' > &RUNE_D &COMB_MACRON_B &RUNE_O &COMB_DIA &RUNE_N &RUNE_Y &RUNE_A
'göktürk' > &RUNE_G &COMB_MACRON &RUNE_K &RUNE_T &RUNE_O &COMB_DIA &RUNE_R &RUNE_K
```

#### Vowel-Consonant Combinations

```keyman
'ba' > &RUNE_B &RUNE_A
'be' > &RUNE_B &RUNE_A &COMB_MACRON
'bi' > &RUNE_B &RUNE_I &COMB_DOT
'bo' > &RUNE_B &RUNE_O
'bu' > &RUNE_B &RUNE_U
```

### Keyboard Shortcuts

#### Common Words

- `Ctrl+G` → `göktürk`
- `Ctrl+Y` → `yeni`
- `Ctrl+T` → `türk`
- `Ctrl+M` → `merhaba`
- `Ctrl+D` → `dünya`

#### Direct Diacritic Insertion

- `Alt+E` → `\u0304` (macron)
- `Alt+I` → `\u0307` (dot)
- `Alt+O` → `\u0308` (diaeresis)
- `Alt+D` → `\u0331` (macron below)

### Auto-Completion

- `merh` + `Tab` → `merhaba`
- `düny` + `Tab` → `dünya`
- `gökt` + `Tab` → `göktürk`

## Mobile Keyboard Layout

### Installation (Android)

#### Android (Gboard)

1. Open Gboard settings
2. Add new keyboard
3. Select "Yeni Göktürk"
4. Enable the keyboard

#### iOS

1. Go to Settings > General > Keyboard
2. Add New Keyboard
3. Select "Yeni Göktürk"
4. Enable the keyboard

### Mobile Features

#### Long Press Support

```json
{
  "a": {
    "primary": "a",
    "secondary": "e",
    "tertiary": "ä"
  },
  "i": {
    "primary": "ı",
    "secondary": "i",
    "tertiary": "ï"
  },
  "o": {
    "primary": "o",
    "secondary": "ö",
    "tertiary": "õ"
  }
}
```

#### Swipe Gestures

```json
{
  "swipe_up": {
    "a": "e",
    "ı": "i",
    "o": "ö",
    "u": "ü"
  },
  "swipe_left": {
    "s": "ş",
    "c": "ç",
    "g": "ğ"
  }
}
```

#### Predictive Text

- **Enabled**: True
- **Dictionary**: Turkish
- **Auto-correction**: True
- **Suggestions**: Common Turkish words

#### Auto-Completion (Android)

```json
{
  "merh": "merhaba",
  "düny": "dünya",
  "gökt": "göktürk",
  "yen": "yeni",
  "tür": "türk"
}
```

### Mobile Layout Layers

#### Main Layer

- **First row**: `q w e r t y u ı o ö p ğ ü`
- **Second row**: `a s d f g h j k l ş i`
- **Third row**: `z x c v b n m ç`
- **Numbers row**: `1 2 3 4 5 6 7 8 9 0`

#### Symbols Layer

- **Numbers and symbols**
- **Punctuation marks**
- **Special characters**

#### Diacritics Layer

- **Direct diacritic insertion**
- **Combining characters**
- **Modifier keys**

## IME Rules Engine

### Rule Processing Order

1. **Context-sensitive rules** (longest match first)
2. **Single-character mappings**
3. **Auto-completion triggers**
4. **Fallback to default behavior**

### Rule Types

#### 1. Direct Mappings

```keyman
'a' > &RUNE_A
'e' > &RUNE_A &COMB_MACRON
```

#### 2. Context-Sensitive Rules

```keyman
'merhaba' > &RUNE_M &RUNE_A &RUNE_R &PUA_H &RUNE_A &RUNE_B &RUNE_A
```

#### 3. Auto-Completion

```keyman
'merh' + 'tab' > 'merhaba'
```

#### 4. Keyboard Shortcuts

```keyman
'ctrl' + 'g' > 'göktürk'
```

### Unicode Normalization

#### NFC (Pre-composed)

- **Preferred for storage**
- **Better performance**
- **Standard Unicode form**

#### NFD (Decomposed)

- **Used for editing**
- **Easier manipulation**
- **Combining character access**

## Visual Design

### Keyboard Appearance

#### PC Layout

- **Standard QWERTY arrangement**
- **Turkish character placement**
- **Visual indicators for diacritics**
- **Color-coded layers**

#### Mobile Layout

- **Touch-optimized key sizes**
- **Gesture-friendly spacing**
- **Visual feedback for long press**
- **Swipe direction indicators**

### Accessibility Features

#### Screen Reader Support

- **Proper labeling**
- **ARIA attributes**
- **Navigation assistance**

#### High Contrast Mode

- **Enhanced visibility**
- **Color scheme options**
- **Customizable themes**

#### Large Text Support

- **Scalable interface**
- **Readable fonts**
- **Touch-friendly targets**

## Performance Optimization

### Typing Speed

- **Optimized rule processing**
- **Minimal latency**
- **Efficient memory usage**

### Battery Impact

- **Low CPU usage**
- **Efficient algorithms**
- **Minimal background processing**

### Memory Usage

- **Compact rule storage**
- **Efficient data structures**
- **Minimal footprint**

## Technical Implementation

### Keyman Integration

#### Keyman File Structure

```bash
yeni-gokturk.kmn
├── Header metadata
├── Unicode definitions
├── Store declarations
├── Rule groups
└── Installation instructions
```

#### Rule Groups

1. **main**: Primary character mappings
2. **context**: Context-sensitive rules
3. **mobile**: Mobile-specific features
4. **advanced**: Advanced functionality

### Mobile Integration

#### Platform APIs

- **Android**: Input Method Service
- **iOS**: Custom Keyboard Extension
- **Cross-platform**: Web-based implementation

#### Gesture Recognition

- **Touch event handling**
- **Swipe direction detection**
- **Long press timing**
- **Multi-touch support**

## Usage Statistics

### Expected Performance

- **Typing speed**: 40-60 WPM
- **Accuracy**: 95%+ with auto-correction
- **Learning curve**: 1-2 weeks for proficiency

### User Experience

- **Intuitive interface**
- **Consistent behavior**
- **Responsive feedback**
- **Error prevention**

## Future Enhancements

### Planned Features

1. **Voice input support**
2. **Advanced predictive text**
3. **Customizable layouts**
4. **Cloud synchronization**
5. **Multi-language support**

### Technical Improvements

1. **Machine learning integration**
2. **Enhanced gesture recognition**
3. **Improved accessibility**
4. **Performance optimization**
5. **Cross-platform consistency**

## Learning Resources

### Documentation

- **User manual**: Step-by-step instructions
- **Video tutorials**: Visual learning guides
- **Practice exercises**: Interactive lessons
- **Reference charts**: Quick lookup tables

### Support

- **Community forum**: User discussions
- **Bug reporting**: Issue tracking
- **Feature requests**: Enhancement proposals
- **Contributions**: Open source development

## Testing & Validation

### Test Cases

1. **Basic character input**
2. **Diacritic insertion**
3. **Context-sensitive rules**
4. **Auto-completion**
5. **Keyboard shortcuts**
6. **Mobile gestures**
7. **Accessibility features**
8. **Performance metrics**

### Quality Assurance

- **Cross-platform testing**
- **Unicode compliance**
- **Accessibility validation**
- **Performance benchmarking**
- **User acceptance testing**

## Conclusion

The Yeni Göktürk IME rules and keyboard layouts provide a comprehensive solution for single-key diacritic insertion, making the writing system more accessible and user-friendly across all platforms.

### Key Benefits

- Single-key diacritic insertion
- Cross-platform compatibility
- Accessibility support
- Performance optimization
- User-friendly interface
- Comprehensive documentation

### Success Metrics

- **User adoption rate**
- **Typing speed improvement**
- **Error reduction**
- **Accessibility compliance**
- **Performance benchmarks**

The implementation provides a solid foundation for widespread adoption of the Yeni Göktürk writing system in digital environments.
