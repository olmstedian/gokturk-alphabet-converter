# Yeni Göktürk Learning Cheat Sheet

## A4 PDF Design Specification

### Overview

This document defines the complete design for a 1-page A4 learning cheat sheet that provides quick reference for the Yeni Göktürk writing system, including character mappings, shortcuts, and sample text.

---

## Page Layout (A4 - 210mm × 297mm)

### Header Section (Top 40mm)

```bash
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  YENİ GÖKTÜRK WRITING SYSTEM  |  Quick Reference Guide                     │
│                                                                             │
│  Latin Alphabet ⇄ Yeni Göktürk Runes  |  Version 1.0                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Main Content Areas

#### 1. Character Mapping Table (Left Column - 140mm width)

```bash
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  LATIN → YENİ GÖKTÜRK MAPPING                                             │
│  ┌─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐            │
│  │ Latin   │ Göktürk │ Unicode │ Latin   │ Göktürk │ Unicode │            │
│  ├─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤            │
│  │ a       │ 𐰀      │ U+10C00 │ ı       │ 𐰁      │ U+10C01 │            │
│  │ e       │ 𐰀̄      │ +0304   │ i       │ 𐰁̇      │ +0307   │            │
│  │ o       │ 𐰃      │ U+10C03 │ ö       │ 𐰃̈      │ +0308   │            │
│  │ u       │ 𐰄      │ U+10C04 │ ü       │ 𐰄̈      │ +0308   │            │
│  │ b       │ 𐰂      │ U+10C02 │ p       │ 𐰂̇      │ +0307   │            │
│  │ c       │ 𐰲̄      │ +0304   │ ç       │ 𐰲      │ U+10C32 │            │
│  │ d       │ 𐰓̱      │ +0331   │ t       │ 𐰓      │ U+10C13 │            │
│  │ f       │ ̇      │ U+E001  │ g       │ 𐰆      │ U+10C06 │            │
│  │ ğ       │ 𐰆̄      │ +0304   │ h       │       │ U+E002  │            │
│  │ j       │ ̈      │ U+E003  │ k       │ 𐰚      │ U+10C1A │            │
│  │ l       │ 𐰋      │ U+10C0B │ m       │ 𐰢      │ U+10C22 │            │
│  │ n       │ 𐰣      │ U+10C23 │ r       │ 𐰼      │ U+10C3C │            │
│  │ s       │ 𐰽      │ U+10C3D │ ş       │ 𐰽̇      │ +0307   │            │
│  │ v       │ ̇      │ U+E004  │ y       │ 𐰖      │ U+10C16 │            │
│  │ z       │ ̱      │ U+E005  │ w       │       │ U+E006  │            │
│  └─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘            │
│                                                                             │
│  DIACRITICS:  ̇ (dot)  ̄ (macron)  ̈ (diaeresis)  ̱ (macron below)        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 2. Keyboard Shortcuts (Right Column - 70mm width)

```bash
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  KEYBOARD SHORTCUTS                                                        │
│                                                                             │
│  Single Key Diacritics:                                                    │
│  ┌─────────┬─────────┬─────────┬─────────┐                                │
│  │ Key     │ Result  │ Key     │ Result  │                                │
│  ├─────────┼─────────┼─────────┼─────────┤                                │
│  │ a       │ 𐰀      │ e       │ 𐰀̄      │                                │
│  │ ı       │ 𐰁      │ i       │ 𐰁̇      │                                │
│  │ o       │ 𐰃      │ ö       │ 𐰃̈      │                                │
│  │ u       │ 𐰄      │ ü       │ 𐰄̈      │                                │
│  │ b       │ 𐰂      │ p       │ 𐰂̇      │                                │
│  │ s       │ 𐰽      │ ş       │ 𐰽̇      │                                │
│  │ g       │ 𐰆      │ ğ       │ 𐰆̄      │                                │
│  │ c       │ 𐰲̄      │ ç       │ 𐰲      │                                │
│  │ d       │ 𐰓̱      │ t       │ 𐰓      │                                │
│  │ f       │ ̇      │ h       │       │                                │
│  │ j       │ ̈      │ v       │ ̇      │                                │
│  │ z       │ ̱      │ w       │       │                                │
│  └─────────┴─────────┴─────────┴─────────┘                                │
│                                                                             │
│  Common Words:                                                             │
│  ┌─────────┬─────────┬─────────┬─────────┐                                │
│  │ Ctrl+G  │ göktürk│ Ctrl+Y  │ yeni    │                                │
│  │ Ctrl+T  │ türk   │ Ctrl+M  │ merhaba│                                │
│  │ Ctrl+D  │ dünya  │ Ctrl+S  │ selam   │                                │
│  └─────────┴─────────┴─────────┴─────────┘                                │
│                                                                             │
│  Direct Diacritics:                                                        │
│  Alt+E → ̄  Alt+I → ̇  Alt+O → ̈  Alt+D → ̱                               │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 3. Sample Sentences (Bottom Section - 120mm height)

```bash
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  SAMPLE SENTENCES                                                          │
│                                                                             │
│  Latin: Merhaba dünya! Bu bir örnek metindir.                            │
│  Göktürk: 𐰢𐰀̄𐰼𐰀𐰂𐰀 𐰓̱𐰄̈𐰣𐰖𐰀! 𐰂𐰄 𐰂𐰁̇𐰼 𐰃̈𐰼𐰣𐰀̄𐰚 𐰢𐰀̄𐰓𐰁̇𐰣𐰓̱𐰁̇𐰼. │
│                                                                             │
│  Latin: Yeni göktürk yazısı ile yazıyoruz.                               │
│  Göktürk: 𐰖𐰀̄𐰣𐰁̇ 𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚 𐰖𐰀̱𐰁𐰽𐰁 𐰁̇𐰋𐰀 𐰖𐰀̱𐰁𐰖𐰆𐰼𐰆̱. │
│                                                                             │
│  Latin: Vatan sevgisi ile dolu kalpler.                                   │
│  Göktürk: ̇𐰀𐰓𐰀𐰣 𐰽𐰀̄̇𐰆𐰁̇𐰽𐰁̇ 𐰁̇𐰋𐰀 𐰓𐰆𐰋𐰆 𐰚𐰀𐰋𐰂𐰼𐰀𐰼. │
│                                                                             │
│  Latin: Zaman zaman eski yazıları okuruz.                                 │
│  Göktürk: ̱𐰀𐰢𐰀𐰣 ̱𐰀𐰢𐰀𐰣 𐰀𐰽𐰚𐰁̇ 𐰖𐰀̱𐰁𐰽𐰁𐰼𐰁 𐰆𐰚𐰆𐰼𐰆̱. │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 4. QR Code and Footer (Bottom 40mm)

```bash
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  SCAN FOR KEYBOARD PACKAGE                                                 │
│                                                                             │
│  ┌─────────────────┐  Project repository: https://github.com/example/yeni-gokturk │
│  │                 │  Contact: contact@example.com                          │
│  │     QR CODE     │  Documentation: Complete keyboard layouts              │
│  │   (64×64mm)    │  License: Open Font License                            │
│  │                 │                                                       │
│  └─────────────────┘  © 2024 Yeni Göktürk Project                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Design Specifications

### Typography

- **Header**: Arial Bold, 18pt, #2C3E50
- **Section Titles**: Arial Bold, 14pt, #34495E
- **Table Headers**: Arial Bold, 12pt, #7F8C8D
- **Body Text**: Arial Regular, 11pt, #2C3E50
- **Göktürk Runes**: Special font, 14pt, #E74C3C
- **Unicode Codes**: Arial Regular, 9pt, #95A5A6

### Color Scheme

- **Primary**: #2C3E50 (Dark Blue)
- **Secondary**: #34495E (Medium Blue)
- **Accent**: #E74C3C (Red for Göktürk runes)
- **Background**: #FFFFFF (White)
- **Borders**: #BDC3C7 (Light Gray)

### Layout Grid

- **Page Size**: A4 (210mm × 297mm)
- **Margins**: 15mm all sides
- **Column Width**: Left 140mm, Right 70mm
- **Row Heights**: Variable based on content
- **Spacing**: 5mm between sections

---

## Content Details

### Character Mapping Table

Complete Latin to Yeni Göktürk conversion with Unicode codes:

| Latin | Göktürk | Unicode | Latin | Göktürk | Unicode |
|-------|---------|---------|-------|---------|---------|
| a | 𐰀 | U+10C00 | ı | 𐰁 | U+10C01 |
| e | 𐰀̄ | +0304 | i | 𐰁̇ | +0307 |
| o | 𐰃 | U+10C03 | ö | 𐰃̈ | +0308 |
| u | 𐰄 | U+10C04 | ü | 𐰄̈ | +0308 |
| b | 𐰂 | U+10C02 | p | 𐰂̇ | +0307 |
| c | 𐰲̄ | +0304 | ç | 𐰲 | U+10C32 |
| d | 𐰓̱ | +0331 | t | 𐰓 | U+10C13 |
| f | ̇ | U+E001 | g | 𐰆 | U+10C06 |
| ğ | 𐰆̄ | +0304 | h |  | U+E002 |
| j | ̈ | U+E003 | k | 𐰚 | U+10C1A |
| l | 𐰋 | U+10C0B | m | 𐰢 | U+10C22 |
| n | 𐰣 | U+10C23 | r | 𐰼 | U+10C3C |
| s | 𐰽 | U+10C3D | ş | 𐰽̇ | +0307 |
| v | ̇ | U+E004 | y | 𐰖 | U+10C16 |
| z | ̱ | U+E005 | w |  | U+E006 |

### Keyboard Shortcuts

Essential shortcuts for quick typing:

#### Single Key Diacritics

| Key | Result | Key | Result |
|-----|--------|-----|--------|
| a | 𐰀 | e | 𐰀̄ |
| ı | 𐰁 | i | 𐰁̇ |
| o | 𐰃 | ö | 𐰃̈ |
| u | 𐰄 | ü | 𐰄̈ |
| b | 𐰂 | p | 𐰂̇ |
| s | 𐰽 | ş | 𐰽̇ |
| g | 𐰆 | ğ | 𐰆̄ |
| c | 𐰲̄ | ç | 𐰲 |
| d | 𐰓̱ | t | 𐰓 |
| f | ̇ | h |  |
| j | ̈ | v | ̇ |
| z | ̱ | w |  |

#### Common Word Shortcuts

| Shortcut | Word | Result |
|----------|------|--------|
| Ctrl+G | göktürk | 𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚 |
| Ctrl+Y | yeni | 𐰖𐰀̄𐰣𐰁̇ |
| Ctrl+T | türk | 𐰓𐰄̈𐰼𐰚 |
| Ctrl+M | merhaba | 𐰢𐰀̄𐰼𐰀𐰂𐰀 |
| Ctrl+D | dünya | 𐰓̱𐰄̈𐰣𐰖𐰀 |
| Ctrl+S | selam | 𐰽𐰀̄𐰋𐰀𐰢 |

#### Direct Diacritic Insertion

- **Alt+E** → Macron (̄)
- **Alt+I** → Dot (̇)
- **Alt+O** → Diaeresis (̈)
- **Alt+D** → Macron below (̱)

### Sample Sentences

Four complete sentences demonstrating the writing system:

1. **Merhaba dünya! Bu bir örnek metindir.**
   → 𐰢𐰀̄𐰼𐰀𐰂𐰀 𐰓̱𐰄̈𐰣𐰖𐰀! 𐰂𐰄 𐰂𐰁̇𐰼 𐰃̈𐰼𐰣𐰀̄𐰚 𐰢𐰀̄𐰓𐰁̇𐰣𐰓̱𐰁̇𐰼.

2. **Yeni göktürk yazısı ile yazıyoruz.**
   → 𐰖𐰀̄𐰣𐰁̇ 𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚 𐰖𐰀̱𐰁𐰽𐰁 𐰁̇𐰋𐰀 𐰖𐰀̱𐰁𐰖𐰆𐰼𐰆̱.

3. **Vatan sevgisi ile dolu kalpler.**
   → ̇𐰀𐰓𐰀𐰣 𐰽𐰀̄̇𐰆𐰁̇𐰽𐰁̇ 𐰁̇𐰋𐰀 𐰓𐰆𐰋𐰆 𐰚𐰀𐰋𐰂𐰼𐰀𐰼.

4. **Zaman zaman eski yazıları okuruz.**
   → ̱𐰀𐰢𐰀𐰣 ̱𐰀𐰢𐰀𐰣 𐰀𐰽𐰚𐰁̇ 𐰖𐰀̱𐰁𐰽𐰁𐰼𐰁 𐰆𐰚𐰆𐰼𐰆̱.

---

## QR Code Implementation

### QR Code Specifications

- **Size**: 64mm × 64mm
- **Error Correction**: Level M (15%)
- **Content**: URL to keyboard package
- **Format**: PNG with transparent background

### QR Code Content

```bash
https://github.com/example/yeni-gokturk/releases/latest/download/yeni-gokturk-keyboard-package.zip
```

### QR Code Generation

```python
import qrcode
from PIL import Image

def generate_qr_code():
    """Generate QR code for keyboard package"""
    
    # QR code data
    url = "https://github.com/example/yeni-gokturk/releases/latest/download/yeni-gokturk-keyboard-package.zip"
    
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    # Create image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Resize to 64mm (approximately 240px at 96 DPI)
    img = img.resize((240, 240), Image.Resampling.NEAREST)
    
    # Save
    img.save("docs/qr-code-keyboard.png")
    print("QR code generated successfully!")

if __name__ == "__main__":
    generate_qr_code()
```

---

## PDF Generation

### PDF Creation Script

```python
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from PIL import Image
import os

def create_cheatsheet_pdf():
    """Create the Yeni Göktürk learning cheat sheet PDF"""
    
    # Create PDF document
    doc = SimpleDocTemplate(
        "docs/yeni-gokturk-cheatsheet.pdf",
        pagesize=A4,
        rightMargin=15*mm,
        leftMargin=15*mm,
        topMargin=15*mm,
        bottomMargin=15*mm
    )
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Create custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#2C3E50'),
        alignment=1,  # Center
        spaceAfter=10*mm
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#34495E'),
        spaceAfter=5*mm
    )
    
    # Build content
    story = []
    
    # Header
    story.append(Paragraph("YENİ GÖKTÜRK WRITING SYSTEM", title_style))
    story.append(Paragraph("Quick Reference Guide | Version 1.0", subtitle_style))
    story.append(Spacer(1, 10*mm))
    
    # Character mapping table
    story.append(Paragraph("LATIN → YENİ GÖKTÜRK MAPPING", subtitle_style))
    
    # Table data
    table_data = [
        ['Latin', 'Göktürk', 'Unicode', 'Latin', 'Göktürk', 'Unicode'],
        ['a', '𐰀', 'U+10C00', 'ı', '𐰁', 'U+10C01'],
        ['e', '𐰀̄', '+0304', 'i', '𐰁̇', '+0307'],
        ['o', '𐰃', 'U+10C03', 'ö', '𐰃̈', '+0308'],
        ['u', '𐰄', 'U+10C04', 'ü', '𐰄̈', '+0308'],
        ['b', '𐰂', 'U+10C02', 'p', '𐰂̇', '+0307'],
        ['c', '𐰲̄', '+0304', 'ç', '𐰲', 'U+10C32'],
        ['d', '𐰓̱', '+0331', 't', '𐰓', 'U+10C13'],
        ['f', '̇', 'U+E001', 'g', '𐰆', 'U+10C06'],
        ['ğ', '𐰆̄', '+0304', 'h', '', 'U+E002'],
        ['j', '̈', 'U+E003', 'k', '𐰚', 'U+10C1A'],
        ['l', '𐰋', 'U+10C0B', 'm', '𐰢', 'U+10C22'],
        ['n', '𐰣', 'U+10C23', 'r', '𐰼', 'U+10C3C'],
        ['s', '𐰽', 'U+10C3D', 'ş', '𐰽̇', '+0307'],
        ['v', '̇', 'U+E004', 'y', '𐰖', 'U+10C16'],
        ['z', '̱', 'U+E005', 'w', '', 'U+E006'],
    ]
    
    # Create table
    table = Table(table_data, colWidths=[25*mm, 30*mm, 25*mm, 25*mm, 30*mm, 25*mm])
    
    # Style table
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#7F8C8D')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ALIGN', (1, 1), (1, -1), 'CENTER'),  # Center Göktürk runes
        ('ALIGN', (4, 1), (4, -1), 'CENTER'),  # Center Göktürk runes
    ]))
    
    story.append(table)
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("DIACRITICS: ̇ (dot)  ̄ (macron)  ̈ (diaeresis)  ̱ (macron below)", styles['Normal']))
    story.append(Spacer(1, 10*mm))
    
    # Sample sentences
    story.append(Paragraph("SAMPLE SENTENCES", subtitle_style))
    
    samples = [
        ("Latin:", "Merhaba dünya! Bu bir örnek metindir."),
        ("Göktürk:", "𐰢𐰀̄𐰼𐰀𐰂𐰀 𐰓̱𐰄̈𐰣𐰖𐰀! 𐰂𐰄 𐰂𐰁̇𐰼 𐰃̈𐰼𐰣𐰀̄𐰚 𐰢𐰀̄𐰓𐰁̇𐰣𐰓̱𐰁̇𐰼."),
        ("Latin:", "Yeni göktürk yazısı ile yazıyoruz."),
        ("Göktürk:", "𐰖𐰀̄𐰣𐰁̇ 𐰆𐰃̈𐰚𐰓𐰄̈𐰼𐰚 𐰖𐰀̱𐰁𐰽𐰁 𐰁̇𐰋𐰀 𐰖𐰀̱𐰁𐰖𐰆𐰼𐰆̱."),
        ("Latin:", "Vatan sevgisi ile dolu kalpler."),
        ("Göktürk:", "̇𐰀𐰓𐰀𐰣 𐰽𐰀̄̇𐰆𐰁̇𐰽𐰁̇ 𐰁̇𐰋𐰀 𐰓𐰆𐰋𐰆 𐰚𐰀𐰋𐰂𐰼𐰀𐰼."),
        ("Latin:", "Zaman zaman eski yazıları okuruz."),
        ("Göktürk:", "̱𐰀𐰢𐰀𐰣 ̱𐰀𐰢𐰀𐰣 𐰀𐰽𐰚𐰁̇ 𐰖𐰀̱𐰁𐰽𐰁𐰼𐰁 𐰆𐰚𐰆𐰼𐰆̱."),
    ]
    
    for label, text in samples:
        story.append(Paragraph(f"<b>{label}</b> {text}", styles['Normal']))
        story.append(Spacer(1, 2*mm))
    
    # Build PDF
    doc.build(story)
    
    # Add QR code and footer
    add_qr_code_and_footer("docs/yeni-gokturk-cheatsheet.pdf")

def add_qr_code_and_footer(pdf_path):
    """Add QR code and footer to the PDF"""
    
    # Open existing PDF
    c = canvas.Canvas(pdf_path, pagesize=A4)
    
    # Add QR code (bottom right)
    qr_image = "docs/qr-code-keyboard.png"
    if os.path.exists(qr_image):
        c.drawImage(qr_image, 140*mm, 20*mm, width=64*mm, height=64*mm)
    
    # Add footer text
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.HexColor('#7F8C8D'))
    
    # Footer information
    footer_texts = [
        "Repository: https://github.com/example/yeni-gokturk",
        "Contact: contact@example.com",
        "Documentation: Complete keyboard layouts",
        "License: Open Font License",
        "© 2024 Yeni Göktürk Project"
    ]
    
    y_position = 15*mm
    for text in footer_texts:
        c.drawString(15*mm, y_position, text)
        y_position -= 4*mm
    
    # Add QR code label
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(colors.HexColor('#2C3E50'))
    c.drawString(15*mm, 85*mm, "SCAN FOR KEYBOARD PACKAGE")
    
    c.save()

if __name__ == "__main__":
    create_cheatsheet_pdf()
    print("Cheat sheet PDF created successfully!")
```

---

## Content Summary

### Essential Information Included

- Complete character mapping (Latin → Yeni Göktürk)  
- Unicode codes for all characters  
- Keyboard shortcuts for quick typing  
- Sample sentences demonstrating usage  
- QR code linking to keyboard package  
- Contact information and project details  

### Design Features

- A4 format for easy printing  
- Clear typography with proper hierarchy  
- Color-coded sections for easy navigation  
- Professional layout with proper spacing  
- QR code integration for digital access  
- Complete Unicode support for all characters  

### Usage Instructions

1. **Print on A4 paper** for physical reference
2. **Scan QR code** to download keyboard package
3. **Use as quick reference** during learning
4. **Share with others** interested in the writing system

The cheat sheet provides everything needed to quickly learn and use the Yeni Göktürk writing system, with clear character mappings, keyboard shortcuts, and sample text for practice.
