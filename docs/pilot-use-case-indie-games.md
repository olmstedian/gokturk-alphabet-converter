# Yeni Göktürk Pilot Use-Case: Indie Video Games

## 3-Month / 6-Month Roadmap for Community Rollout

### Overview

This document outlines a comprehensive pilot implementation of the Yeni Göktürk writing system in the indie video game community, providing a complete roadmap for release, outreach, and feedback integration.

---

## Pilot Niche: Indie Video Games

### Why Indie Games?

- **Creative Freedom**: Indie developers embrace unique aesthetics and cultural elements
- **Community-Driven**: Strong feedback loops and community engagement
- **Technical Innovation**: Open to experimental UI/UX approaches
- **Cultural Representation**: Growing demand for authentic cultural content
- **Viral Potential**: Unique features can generate significant social media attention

### Target Games

1. **Historical Strategy Games** (Civilization-like)
2. **Fantasy RPGs** with ancient civilizations
3. **Educational Games** about Turkish history
4. **Visual Novels** with cultural themes
5. **Puzzle Games** with runic elements

---

## Section 1: Glyph Change List

### Unicode/PUA Code Specifications

#### Base Göktürk Runes (U+10C00-U+10C4F)

```bash
U+10C00: 𐰀 (a) - Base a rune
U+10C01: 𐰁 (ı) - Base ı rune  
U+10C02: 𐰂 (b) - Base b rune
U+10C03: 𐰃 (o) - Base o rune
U+10C04: 𐰄 (u) - Base u rune
U+10C06: 𐰆 (g) - Base g rune
U+10C0B: 𐰋 (l) - Base l rune
U+10C13: 𐰓 (d/t) - Base d/t rune
U+10C16: 𐰖 (y) - Base y rune
U+10C1A: 𐰚 (k) - Base k rune
U+10C22: 𐰢 (m) - Base m rune
U+10C23: 𐰣 (n) - Base n rune
U+10C32: 𐰲 (ç) - Base ç rune
U+10C3C: 𐰼 (r) - Base r rune
U+10C3D: 𐰽 (s) - Base s rune
```

#### PUA Characters for Differentiation (U+E000-U+E0FF)

```bash
U+E001:  (f) - PUA F base
U+E002:  (h) - PUA H base  
U+E003:  (j) - PUA J base
U+E004:  (v) - PUA V base
U+E005:  (z) - PUA Z base
U+E006:  (w) - PUA W base
```

#### Combining Diacritics

```bash
U+0304: ̄ (macron) - Above combining mark
U+0307: ̇ (dot) - Above combining mark
U+0308: ̈ (diaeresis) - Above combining mark
U+0331: ̱ (macron below) - Below combining mark
U+0332: ̲ (low line) - Below combining mark
```

### SVG Sketch Links

```bash
Base Runes: https://github.com/example/yeni-gokturk/tree/main/fonts/sketches/base-runes.svg
PUA Characters: https://github.com/example/yeni-gokturk/tree/main/fonts/sketches/pua-characters.svg
Combining Marks: https://github.com/example/yeni-gokturk/tree/main/fonts/sketches/combining-marks.svg
```

### ASCII Art Representations

```bash
𐰀 (a)    𐰁 (ı)    𐰂 (b)    𐰃 (o)    𐰄 (u)
┌─┐       ┌─┐       ┌─┐       ┌─┐       ┌─┐
│ │       │ │       │ │       │ │       │ │
└─┘       └─┘       └─┘       └─┘       └─┘

𐰆 (g)    𐰋 (l)    𐰓 (d)    𐰖 (y)    𐰚 (k)
┌─┐       │ │       ┌─┐       ┌─┐       ┌─┐
│ │       │ │       │ │       │ │       │ │
└─┘       │ │       └─┘       └─┘       └─┘

PUA Characters:
 (f)      (h)      (j)      (v)      (z)
┌─┐       │ │      ┌─┐      ┌─┐      ┌─┐
│ │       │ │      │ │      │ │      │ │
└─┘       │ │      └─┘      └─┘      └─┘
```

---

## Section 2: IME/Keyman Rule Files

### PC Keyman Rules (yeni-gokturk.kmn)

```keyman
c Yeni Göktürk Keyboard
c Version: 1.0
c Author: Yeni Göktürk Project
c License: OFL

c Header
c
c This keyboard is designed for the Yeni Göktürk writing system.
c It provides single-key diacritic insertion and common word shortcuts.

c Store
store(OPTIONS) 'useFileName'
store(KEYBOARDVERSION) '1.0'
store(TARGETS) 'any'
store(KEYBOARDNAME) 'Yeni Göktürk'
store(COPYRIGHT) '© 2024 Yeni Göktürk Project'
store(LAYOUTFILE) 'yeni-gokturk.kvk'

c Begin Unicode
&YeniGokturk > use(main)

c Main rules
c Single key diacritics
'a' > '𐰀'
'e' > '𐰀̄'
'ı' > '𐰁'
'i' > '𐰁̇'
'o' > '𐰃'
'ö' > '𐰃̈'
'u' > '𐰄'
'ü' > '𐰄̈'
'b' > '𐰂'
'p' > '𐰂̇'
'c' > '𐰲̄'
'ç' > '𐰲'
'd' > '𐰓̱'
't' > '𐰓'
'f' > ''
'h' > ''
'j' > ''
'v' > ''
'z' > ''
'w' > ''
'g' > '𐰆'
'ğ' > '𐰆̄'
'k' > '𐰚'
'l' > '𐰋'
'm' > '𐰢'
'n' > '𐰣'
'r' > '𐰼'
's' > '𐰽'
'ş' > '𐰽̇'
'y' > '𐰖'

c Common word shortcuts
'g' + 'ö' + 'k' + 't' + 'ü' + 'r' + 'k' > '𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚'
'y' + 'e' + 'n' + 'i' > '𐰖𐰀̄𐰣𐰁̇'
't' + 'ü' + 'r' + 'k' > '𐰓𐰄̈𐰼𐰚'
'm' + 'e' + 'r' + 'h' + 'a' + 'b' + 'a' > '𐰢𐰀̄𐰼𐰀𐰂𐰀'
'd' + 'ü' + 'n' + 'y' + 'a' > '𐰓̱𐰄̈𐰣𐰖𐰀'
's' + 'e' + 'l' + 'a' + 'm' > '𐰽𐰀̄𐰋𐰀𐰢'

c Direct diacritic insertion
'Alt' + 'E' > '̄'
'Alt' + 'I' > '̇'
'Alt' + 'O' > '̈'
'Alt' + 'D' > '̱'
```

### Mobile IME Rules (Android/iOS)

```json
{
  "keyboard_name": "Yeni Göktürk",
  "version": "1.0",
  "author": "Yeni Göktürk Project",
  "license": "OFL",
  "rules": {
    "single_key_diacritics": {
      "a": "𐰀",
      "e": "𐰀̄",
      "ı": "𐰁",
      "i": "𐰁̇",
      "o": "𐰃",
      "ö": "𐰃̈",
      "u": "𐰄",
      "ü": "𐰄̈",
      "b": "𐰂",
      "p": "𐰂̇",
      "c": "𐰲̄",
      "ç": "𐰲",
      "d": "𐰓̱",
      "t": "𐰓",
      "f": "",
      "h": "",
      "j": "",
      "v": "",
      "z": "",
      "w": "",
      "g": "𐰆",
      "ğ": "𐰆̄",
      "k": "𐰚",
      "l": "𐰋",
      "m": "𐰢",
      "n": "𐰣",
      "r": "𐰼",
      "s": "𐰽",
      "ş": "𐰽̇",
      "y": "𐰖"
    },
    "common_words": {
      "göktürk": "𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚",
      "yeni": "𐰖𐰀̄𐰣𐰁̇",
      "türk": "𐰓𐰄̈𐰼𐰚",
      "merhaba": "𐰢𐰀̄𐰼𐰀𐰂𐰀",
      "dünya": "𐰓̱𐰄̈𐰣𐰖𐰀",
      "selam": "𐰽𐰀̄𐰋𐰀𐰢"
    },
    "direct_diacritics": {
      "Alt+E": "̄",
      "Alt+I": "̇",
      "Alt+O": "̈",
      "Alt+D": "̱"
    },
    "swipe_gestures": {
      "swipe_up": {
        "a": "e",
        "ı": "i",
        "o": "ö",
        "u": "ü"
      },
      "swipe_down": {
        "e": "a",
        "i": "ı",
        "ö": "o",
        "ü": "u"
      },
      "swipe_left": {
        "s": "ş",
        "c": "ç",
        "g": "ğ"
      },
      "swipe_right": {
        "ş": "s",
        "ç": "c",
        "ğ": "g"
      }
    },
    "long_press_options": {
      "a": ["a", "e", "ä"],
      "ı": ["ı", "i", "ï"],
      "o": ["o", "ö", "õ"],
      "u": ["u", "ü", "ù"],
      "s": ["s", "ş", "ß"],
      "c": ["c", "ç", "ć"],
      "g": ["g", "ğ", "ĝ"]
    }
  }
}
```

---

## Section 3: Font Specification

### Font Family Specifications

| Style | Weight | Use Case | File Name |
|-------|--------|----------|-----------|
| Regular | 400 | Game UI text | YeniGokturk-Regular.ttf |
| Bold | 700 | Headers, emphasis | YeniGokturk-Bold.ttf |
| Italic | 400 | Quotes, foreign text | YeniGokturk-Italic.ttf |
| Mono | 400 | Code, technical | YeniGokturkMono-Regular.ttf |

### Unicode Range Support

| Range | Description | Characters | Game Usage |
|-------|-------------|------------|------------|
| U+10C00-U+10C4F | Old Turkic (Göktürk) | Base runes | Main text, UI elements |
| U+E000-U+E0FF | Private Use Area | Differentiated glyphs | Special characters |
| U+0307 | COMBINING DOT ABOVE | Diacritic marks | Vowel modifications |
| U+0308 | COMBINING DIAERESIS | Diacritic marks | Vowel modifications |
| U+0304 | COMBINING MACRON | Diacritic marks | Vowel modifications |
| U+0331 | COMBINING MACRON BELOW | Diacritic marks | Consonant modifications |
| U+0332 | COMBINING LOW LINE | Diacritic marks | Consonant modifications |

### Game-Specific Character Mappings

| Game Context | Latin | Göktürk | Unicode | Usage |
|--------------|-------|---------|---------|-------|
| Character Names | a, e, ı, i, o, ö, u, ü | 𐰀, 𐰀̄, 𐰁, 𐰁̇, 𐰃, 𐰃̈, 𐰄, 𐰄̈ | U+10C00-U+10C04 | Player names, NPC names |
| Item Names | b, p, c, ç, d, t | 𐰂, 𐰂̇, 𐰲̄, 𐰲, 𐰓̱, 𐰓 | U+10C02, U+10C32, U+10C13 | Equipment, artifacts |
| Location Names | g, ğ, k, l, m, n | 𐰆, 𐰆̄, 𐰚, 𐰋, 𐰢, 𐰣 | U+10C06, U+10C1A, U+10C0B, U+10C22, U+10C23 | Cities, regions |
| Special Items | f, h, j, v, z, w | , , , , , | U+E001-U+E006 | Magic items, rare artifacts |
| UI Elements | r, s, ş, y | 𐰼, 𐰽, 𐰽̇, 𐰖 | U+10C3C, U+10C3D, U+10C16 | Buttons, labels |

### OpenType Features for Games

| Feature | Description | Game Implementation |
|---------|-------------|-------------------|
| `mark` | Mark positioning | Automatic diacritic alignment |
| `mkmk` | Mark to mark positioning | Multiple diacritics support |
| `rlig` | Required ligatures | Common word combinations |
| `kern` | Kerning | Optimized character spacing |
| `calt` | Contextual alternates | Smart glyph substitution |
| `locl` | Localized forms | Turkish-specific forms |

---

## Section 4: Learning Sheet Content

### Game Developer Quick Reference

```markdown
# Yeni Göktürk for Game Developers
## Quick Reference Guide

### Character Integration
- **Player Names**: Use base runes for character creation
- **Item Names**: Combine runes for unique equipment names
- **Location Names**: Create authentic place names
- **UI Elements**: Maintain readability in small sizes

### Implementation Tips
1. **Font Loading**: Include all four font weights
2. **Fallback System**: Provide Latin fallback for unsupported systems
3. **Input Methods**: Integrate IME for player text input
4. **Localization**: Support both Turkish and English contexts

### Common Game Terms
| English | Turkish | Göktürk |
|---------|---------|---------|
| Sword | Kılıç | 𐰚𐰁𐰋𐰲 |
| Shield | Kalkan | 𐰚𐰀𐰋𐰚𐰀𐰣 |
| Armor | Zırh | 𐰀𐰼𐰢𐰆𐰼 |
| Magic | Büyü | 𐰂𐰄𐰖𐰄 |
| Hero | Kahraman | 𐰚𐰀𐰴𐰼𐰢𐰀𐰣 |

### Technical Requirements
- **Font Files**: TTF, OTF, WOFF2 formats
- **Unicode Support**: Full range U+10C00-U+10C4F + PUA
- **Input Methods**: Keyman, IME integration
- **Fallback**: Graceful degradation to Latin
```

### Player Learning Guide

```markdown
# Yeni Göktürk Writing System
## For Game Players

### Basic Characters
Learn these 10 essential runes for game interaction:

| Latin | Göktürk | Sound | Game Use |
|-------|---------|-------|----------|
| a | 𐰀 | ah | Character names |
| e | 𐰀̄ | eh | Item names |
| ı | 𐰁 | ih | Location names |
| i | 𐰁̇ | ee | Magic spells |
| o | 𐰃 | oh | Commands |
| ö | 𐰃̈ | ur | Special items |
| u | 𐰄 | oo | NPC names |
| ü | 𐰄̈ | ew | Quest items |
| b | 𐰂 | b | Equipment |
| s | 𐰽 | s | Skills |

### Quick Tips
1. **Start Simple**: Use basic runes for your character name
2. **Practice Common Words**: Learn item and location names
3. **Use the IME**: Enable the Yeni Göktürk keyboard
4. **Explore Gradually**: Try more complex combinations

### Game Integration
- **Character Creation**: Name your hero with Göktürk runes
- **Item Identification**: Learn to read equipment names
- **Quest Reading**: Understand mission descriptions
- **Chat System**: Communicate with other players
```

---

## Section 5: Pilot Project Plan

### Phase 1: Foundation (Months 1-2)

#### Technical Development

- [ ] **Week 1-2**: Complete font family development
  - Finalize all four styles (Regular, Bold, Italic, Mono)
  - Implement OpenType features for diacritic alignment
  - Create web fonts (WOFF2) for browser compatibility
  - Test cross-platform compatibility

- [ ] **Week 3-4**: IME/Keyboard development
  - Complete Keyman rules for PC
  - Develop mobile IME for Android/iOS
  - Create installation packages
  - Test on multiple devices

- [ ] **Week 5-6**: Documentation and learning materials
  - Finalize learning cheat sheet
  - Create video tutorials
  - Develop interactive web demo
  - Write technical integration guide

#### Community Preparation

- [ ] **Week 7-8**: Target identification and outreach
  - Research indie game developers interested in cultural content
  - Identify 5-10 potential pilot partners
  - Create pitch materials and demo
  - Establish communication channels

### Phase 2: Pilot Implementation (Months 3-4)

#### Partner Onboarding

- [ ] **Month 3**: First pilot partnerships
  - Sign agreements with 3-5 indie developers
  - Provide technical support and resources
  - Implement Yeni Göktürk in their games
  - Create integration tutorials

#### Game Integration

- [ ] **Month 4**: Active development
  - Support developers during implementation
  - Collect feedback on technical issues
  - Refine font and IME based on real usage
  - Document integration challenges and solutions

### Phase 3: Community Expansion (Months 5-6)

#### Public Release

- [ ] **Month 5**: Public launch
  - Release font family and IME publicly
  - Launch learning materials and tutorials
  - Create showcase of pilot game integrations
  - Establish community forums and support

#### Community Building

- [ ] **Month 6**: Community growth
  - Organize developer workshops and events
  - Create showcase of successful integrations
  - Develop additional learning resources
  - Plan expansion to other game genres

### Detailed Timeline

#### Month 1: Foundation

```bash
Week 1: Font development completion
Week 2: IME/Keyboard development
Week 3: Documentation creation
Week 4: Community research and outreach
```

#### Month 2: Preparation

```bash
Week 5: Pilot partner identification
Week 6: Technical support preparation
Week 7: Integration tutorials creation
Week 8: Partnership agreements
```

#### Month 3: Implementation

```bash
Week 9: First pilot integrations
Week 10: Technical support and feedback
Week 11: Refinement based on usage
Week 12: Documentation updates
```

#### Month 4: Development

```bash
Week 13: Active game development support
Week 14: Community feedback collection
Week 15: Font and IME refinements
Week 16: Integration case studies
```

#### Month 5: Launch

```bash
Week 17: Public release preparation
Week 18: Launch event and announcements
Week 19: Community forum establishment
Week 20: Showcase creation
```

#### Month 6: Growth

```bash
Week 21: Developer workshops
Week 22: Community expansion
Week 23: Additional resource development
Week 24: Future planning and roadmap
```

### Success Metrics

#### Technical Metrics

- **Font Downloads**: Target 1,000+ downloads in first 6 months
- **IME Installations**: Target 500+ active users
- **Integration Success**: 80%+ successful game integrations
- **Performance**: <100ms font loading time

#### Community Metrics

- **Pilot Partners**: 5+ indie developers actively using the system
- **Community Members**: 200+ developers in community forums
- **Showcase Games**: 3+ games publicly released with Yeni Göktürk
- **Feedback Quality**: 90%+ positive feedback from pilot partners

#### Cultural Impact Metrics

- **Media Coverage**: 10+ articles/blog posts about the project
- **Educational Use**: 5+ educational institutions adopting the system
- **Cultural Recognition**: Recognition from Turkish cultural organizations
- **Open Source Adoption**: 50+ forks of the project on GitHub

### Risk Mitigation

#### Technical Risks

- **Font Compatibility**: Provide multiple format support and fallbacks
- **IME Integration**: Create comprehensive installation guides
- **Performance Issues**: Optimize font files and loading times
- **Platform Support**: Test on all major platforms (Windows, macOS, Linux, Mobile)

#### Community Risks

- **Low Adoption**: Focus on high-quality pilot partnerships
- **Negative Feedback**: Maintain open communication and rapid iteration
- **Cultural Sensitivity**: Work with Turkish cultural experts
- **Technical Barriers**: Provide extensive documentation and support

### Resource Requirements

#### Technical Resources

- **Font Development**: 2-3 weeks of dedicated development time
- **IME Development**: 2-3 weeks for keyboard and mobile IME
- **Documentation**: 1-2 weeks for comprehensive guides
- **Testing**: Ongoing testing across platforms and devices

#### Community Resources

- **Partnership Management**: Dedicated community manager
- **Technical Support**: Developer relations specialist
- **Content Creation**: Educational content creator
- **Event Organization**: Community events coordinator

### Budget Estimate (6 Months)

#### Development Costs

- **Font Development**: $5,000
- **IME Development**: $3,000
- **Documentation**: $2,000
- **Testing & QA**: $1,500

#### Community Costs

- **Partnership Management**: $4,000
- **Content Creation**: $3,000
- **Events & Workshops**: $2,500
- **Marketing & Outreach**: $2,000

#### Total Budget: $23,000

### Expected Outcomes

#### Short-term (3 Months)

- Complete technical foundation
- 3-5 pilot partnerships established
- Initial community of 50+ developers
- First game integrations completed

#### Medium-term (6 Months)

- Public release with 1,000+ downloads
- 5+ games using Yeni Göktürk
- Active community of 200+ developers
- Recognition in indie game community

#### Long-term (1 Year)

- Established as cultural writing system for games
- 10+ games using the system
- Educational adoption in schools/universities
- Potential for expansion to other media

This pilot project provides a comprehensive roadmap for introducing the Yeni Göktürk writing system to the indie game community, with clear technical specifications, community engagement strategies, and measurable success metrics.
