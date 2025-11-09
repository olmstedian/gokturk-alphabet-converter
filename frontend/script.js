// Enhanced Göktürk rune mapping with PUA support
const RUNES = {
    // Vowels
    "a": "𐰀",
    "e": "𐰀\u0308",  // diaeresis marks the front vowel (consistent with Python mapping)
    "ı": "𐰁",
    "i": "𐰁\u0307",
    "o": "𐰃",
    "ö": "𐰃\u0308",
    "u": "𐰄",
    "ü": "𐰄\u0308",
    
    // Consonants
    "b": "𐰂",
    "p": "𐰂\u0307",
    "c": "𐰲\u0304",
    "ç": "𐰲",
    "d": "𐰓\u0331",
    "f": "𐰴\u0307", // Fallback F with dot (matches Python fallback)
    "g": "𐰆",
    "ğ": "𐰆\u0304", // g with macron
    "h": "𐰴", // Fallback H (matches Python fallback)
    "j": "𐰖\u0308", // Fallback J with diaeresis (matches Python fallback)
    "k": "𐰚",
    "l": "𐰋",
    "m": "𐰢",
    "n": "𐰣",
    "r": "𐰼",
    "s": "𐰽",
    "ş": "𐰽\u0307",
    "t": "𐰓",
    "v": "𐰖\u0307", // Fallback V with dot (matches Python fallback)
    "y": "𐰖",
    "z": "𐰖\u0332", // Fallback Z with double underline (matches Python fallback)
    "w": "𐰖\u0304", // Fallback W with macron (matches Python fallback)
    "x": "𐰽\u0304", // x with macron
    "q": "𐰆\u0331", // q with macron below
};

// Reverse mapping for Göktürk to Latin
const REVERSE_RUNES = {};
for (const [latin, rune] of Object.entries(RUNES)) {
    REVERSE_RUNES[rune] = latin;
}

// Common word shortcuts
const WORD_SHORTCUTS = {
    "göktürk": "𐰆𐰃\u0308𐰚𐰓𐰄\u0308𐰼𐰚",
    "yeni": "𐰖𐰀\u0308𐰣𐰁\u0307",
    "türk": "𐰓𐰄\u0308𐰼𐰚",
    "merhaba": "𐰢𐰀\u0308𐰼𐰴𐰀𐰂𐰀",
    "dünya": "𐰓\u0331𐰄\u0308𐰣𐰖𐰀",
    "selam": "𐰽𐰀\u0308𐰋𐰀𐰢"
};

// DOM elements
const latinInput = document.getElementById('latin-input');
const gokturkOutput = document.getElementById('gokturk-output');
const reverseOutput = document.getElementById('reverse-output');
const convertBtn = document.getElementById('convert-btn');
const clearBtn = document.getElementById('clear-btn');
const copyBtn = document.getElementById('copy-btn');
const reverseBtn = document.getElementById('reverse-btn');
const autoConvertToggle = document.getElementById('auto-convert');

// Navigation elements
const navBtns = document.querySelectorAll('.nav-btn');
const contentSections = document.querySelectorAll('.content-section');

// Enhanced transliteration function with word shortcuts
function transliterate(text) {
    if (!text) return '';
    
    let result = text;
    
    // Apply word shortcuts first
    for (const [word, rune] of Object.entries(WORD_SHORTCUTS)) {
        const regex = new RegExp(word, 'gi');
        result = result.replace(regex, rune);
    }
    
    // Then apply character-by-character conversion
    let finalResult = '';
    let unsupportedChars = [];
    
    for (const char of result) {
        const lowerChar = char.toLowerCase();
        if (RUNES[lowerChar]) {
            finalResult += RUNES[lowerChar];
        } else {
            finalResult += char; // Keep unsupported characters as-is
            if (!char.match(/\s/) && !unsupportedChars.includes(char)) {
                unsupportedChars.push(char);
            }
        }
    }
    
    // Show warning for unsupported characters
    if (unsupportedChars.length > 0) {
        console.warn('Unsupported characters:', unsupportedChars);
    }
    
    return finalResult;
}

// Enhanced reverse transliteration function
function reverseTransliterate(text) {
    if (!text) return '';
    
    // Normalize the text to handle combining characters
    const normalized = text.normalize('NFC');
    
    // Create reverse mapping with longest matches first
    const sortedRunes = Object.keys(REVERSE_RUNES).sort((a, b) => b.length - a.length);
    
    let result = '';
    let i = 0;
    
    while (i < normalized.length) {
        let foundRune = null;
        
        // Check if this character starts a rune sequence
        for (const rune of sortedRunes) {
            if (normalized.substring(i, i + rune.length) === rune) {
                foundRune = REVERSE_RUNES[rune];
                i += rune.length;
                break;
            }
        }
        
        if (foundRune !== null) {
            result += foundRune;
        } else {
            result += normalized[i];
            i++;
        }
    }
    
    return result;
}

// Convert Latin to Göktürk
async function convertToGokturk() {
    const text = latinInput.value;
    if (!text) {
        showFeedback('Please enter text to convert', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                direction: 'latin_to_gokturk'
            })
        });
        
        if (response.ok) {
            const data = await response.json();
            gokturkOutput.textContent = data.converted;
            showFeedback('Text converted successfully!', 'success');
        } else {
            console.error('Conversion failed');
            // Fallback to client-side conversion
            const converted = transliterate(text);
            gokturkOutput.textContent = converted;
            showFeedback('Using client-side conversion (API unavailable)', 'error');
        }
    } catch (error) {
        console.error('API error, using fallback:', error);
        // Fallback to client-side conversion
        const converted = transliterate(text);
        gokturkOutput.textContent = converted;
        showFeedback('Using client-side conversion (API unavailable)', 'error');
    }
}

// Convert Göktürk to Latin
async function convertToLatin() {
    const text = gokturkOutput.textContent;
    if (!text) {
        showFeedback('Please enter Göktürk text to convert', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                direction: 'gokturk_to_latin'
            })
        });
        
        if (response.ok) {
            const data = await response.json();
            reverseOutput.textContent = data.converted;
            showFeedback('Text converted successfully!', 'success');
        } else {
            console.error('Reverse conversion failed');
            // Fallback to client-side conversion
            const converted = reverseTransliterate(text);
            reverseOutput.textContent = converted;
            showFeedback('Using client-side conversion (API unavailable)', 'error');
        }
    } catch (error) {
        console.error('API error, using fallback:', error);
        // Fallback to client-side conversion
        const converted = reverseTransliterate(text);
        reverseOutput.textContent = converted;
        showFeedback('Using client-side conversion (API unavailable)', 'error');
    }
}

// Clear all inputs
function clearAll() {
    latinInput.value = '';
    gokturkOutput.textContent = '';
    reverseOutput.textContent = '';
}

// Copy Göktürk text to clipboard
async function copyToClipboard() {
    const text = gokturkOutput.textContent;
    if (!text) {
        showFeedback('No text to copy!', 'error');
        return;
    }
    
    try {
        await navigator.clipboard.writeText(text);
        showFeedback('Göktürk text copied to clipboard!', 'success');
    } catch (err) {
        console.error('Modern clipboard API failed, trying fallback:', err);
        // Fallback for older browsers
        try {
            const textArea = document.createElement('textarea');
            textArea.value = text;
            textArea.style.position = 'fixed';
            textArea.style.left = '-999999px';
            textArea.style.top = '-999999px';
            document.body.appendChild(textArea);
            textArea.select();
            const success = document.execCommand('copy');
            document.body.removeChild(textArea);
            
            if (success) {
                showFeedback('Göktürk text copied to clipboard!', 'success');
            } else {
                showFeedback('Failed to copy text. Please copy manually.', 'error');
            }
        } catch (fallbackErr) {
            console.error('Fallback clipboard method failed:', fallbackErr);
            showFeedback('Failed to copy text. Please copy manually.', 'error');
        }
    }
}

// Show feedback message
function showFeedback(message, type = 'success') {
    // Remove existing feedback
    const existing = document.querySelector('.copy-feedback');
    if (existing) {
        existing.remove();
    }
    
    const feedback = document.createElement('div');
    feedback.className = `copy-feedback ${type}`;
    feedback.textContent = message;
    feedback.style.background = type === 'success' ? '#28a745' : '#dc3545';
    
    document.body.appendChild(feedback);
    
    // Show feedback
    setTimeout(() => feedback.classList.add('show'), 100);
    
    // Hide feedback after 3 seconds
    setTimeout(() => {
        feedback.classList.remove('show');
        setTimeout(() => feedback.remove(), 300);
    }, 3000);
}

// Navigation functionality
function switchSection(sectionId) {
    // Hide all sections
    contentSections.forEach(section => {
        section.classList.remove('active');
    });
    
    // Remove active class from all nav buttons
    navBtns.forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected section
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
        targetSection.classList.add('active');
    }
    
    // Add active class to clicked button
    const activeBtn = document.querySelector(`[data-section="${sectionId}"]`);
    if (activeBtn) {
        activeBtn.classList.add('active');
    }
}

// Event listeners for navigation
navBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const sectionId = btn.getAttribute('data-section');
        switchSection(sectionId);
    });
});

// Event listeners for translator
convertBtn.addEventListener('click', convertToGokturk);
clearBtn.addEventListener('click', clearAll);
copyBtn.addEventListener('click', copyToClipboard);
reverseBtn.addEventListener('click', convertToLatin);

// Auto-convert functionality
let autoConvertTimeout;
latinInput.addEventListener('input', () => {
    if (autoConvertToggle.checked) {
        clearTimeout(autoConvertTimeout);
        autoConvertTimeout = setTimeout(convertToGokturk, 300);
    }
});

// Allow editing output areas
gokturkOutput.addEventListener('input', () => {
    if (autoConvertToggle.checked) {
        clearTimeout(autoConvertTimeout);
        autoConvertTimeout = setTimeout(convertToLatin, 300);
    }
});

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl+Enter to convert
    if (e.ctrlKey && e.key === 'Enter') {
        e.preventDefault();
        convertToGokturk();
    }
    
    // Ctrl+Shift+C to copy
    if (e.ctrlKey && e.shiftKey && e.key === 'C') {
        e.preventDefault();
        copyToClipboard();
    }
    
    // Ctrl+L to clear
    if (e.ctrlKey && e.key === 'l') {
        e.preventDefault();
        clearAll();
    }
    
    // Word shortcuts
    if (e.ctrlKey) {
        switch (e.key.toLowerCase()) {
            case 'g':
                e.preventDefault();
                latinInput.value = 'göktürk';
                convertToGokturk();
                break;
            case 'y':
                e.preventDefault();
                latinInput.value = 'yeni';
                convertToGokturk();
                break;
            case 't':
                e.preventDefault();
                latinInput.value = 'türk';
                convertToGokturk();
                break;
        }
    }
});

// Initialize with sample text and show translator section
window.addEventListener('load', () => {
    // Check if all required elements are present
    const requiredElements = [
        'latin-input', 'gokturk-output', 'reverse-output',
        'convert-btn', 'clear-btn', 'copy-btn', 'reverse-btn', 'auto-convert'
    ];
    
    const missingElements = requiredElements.filter(id => !document.getElementById(id));
    if (missingElements.length > 0) {
        console.error('Missing required elements:', missingElements);
        showFeedback('Some UI elements are missing. Please refresh the page.', 'error');
    }
    
    // Show translator section by default
    switchSection('translator');
    
    // Initialize with sample text
    latinInput.value = 'Merhaba dünya! Bu bir örnek metindir. Yeni göktürk yazısı ile yazıyoruz.';
    convertToGokturk();
    
    // Add smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // Log successful initialization
    console.log('Yeni Göktürk frontend initialized successfully');
});

// Add analytics tracking for feature usage
function trackFeatureUsage(feature) {
    // This would integrate with your analytics service
    console.log(`Feature used: ${feature}`);
    
    // Example: Google Analytics
    if (typeof gtag !== 'undefined') {
        gtag('event', 'feature_usage', {
            'feature_name': feature,
            'event_category': 'user_interaction'
        });
    }
}

// Track various user interactions
document.addEventListener('click', (e) => {
    if (e.target.matches('.nav-btn')) {
        trackFeatureUsage('navigation');
    } else if (e.target.matches('#convert-btn')) {
        trackFeatureUsage('convert_to_gokturk');
    } else if (e.target.matches('#reverse-btn')) {
        trackFeatureUsage('convert_to_latin');
    } else if (e.target.matches('#copy-btn')) {
        trackFeatureUsage('copy_text');
    } else if (e.target.matches('.download-btn')) {
        trackFeatureUsage('download_resource');
    } else if (e.target.matches('.pilot-link')) {
        trackFeatureUsage('pilot_project_link');
    }
});

// Add performance monitoring
window.addEventListener('load', () => {
    // Track page load performance
    if ('performance' in window) {
        const loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
        console.log(`Page load time: ${loadTime}ms`);
        
        if (typeof gtag !== 'undefined') {
            gtag('event', 'timing_complete', {
                'name': 'load',
                'value': loadTime
            });
        }
    }
});

// Add error handling for unsupported browsers
function checkBrowserSupport() {
    const isModernBrowser = 'normalize' in String.prototype;
    
    if (!isModernBrowser) {
        showFeedback('Your browser may not support all features. Please update to a modern browser.', 'error');
    }
}

// Check browser support on load
checkBrowserSupport();

// New feature implementations

// Character mapping tool
const charInput = document.getElementById('char-input');
const mapCharBtn = document.getElementById('map-char');
const mappingDisplay = document.getElementById('mapping-display');
const latinChar = mappingDisplay.querySelector('.latin-char');
const gokturkChar = mappingDisplay.querySelector('.gokturk-char');

mapCharBtn.addEventListener('click', () => {
    const char = charInput.value.toLowerCase();
    if (char && RUNES[char]) {
        latinChar.textContent = char;
        gokturkChar.textContent = RUNES[char];
        charInput.value = '';
    }
});

charInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        mapCharBtn.click();
    }
});

// Font family selector
const fontFamilySelect = document.getElementById('font-family-select');
const applyFontBtn = document.getElementById('apply-font');

applyFontBtn.addEventListener('click', () => {
    const selectedFont = fontFamilySelect.value;
    const gokturkOutput = document.getElementById('gokturk-output');
    
    switch (selectedFont) {
        case 'gokturk':
            gokturkOutput.style.fontFamily = 'Yeni Göktürk, Inter, sans-serif';
            break;
        case 'mono':
            gokturkOutput.style.fontFamily = 'Monaco, Consolas, monospace';
            break;
        case 'serif':
            gokturkOutput.style.fontFamily = 'Georgia, Times, serif';
            break;
        default:
            gokturkOutput.style.fontFamily = 'Inter, sans-serif';
    }
    
    showFeedback(`Font changed to ${fontFamilySelect.options[fontFamilySelect.selectedIndex].text}`, 'success');
});

// Game integration demo
const gameTextDisplay = document.getElementById('game-text-display');
const applyGokturkBtn = document.getElementById('apply-gokturk');
const resetGameBtn = document.getElementById('reset-game');

const originalGameText = gameTextDisplay.textContent;

applyGokturkBtn.addEventListener('click', async () => {
    const text = gameTextDisplay.textContent;
    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                direction: 'latin_to_gokturk'
            })
        });
        
        if (response.ok) {
            const data = await response.json();
            gameTextDisplay.textContent = data.converted;
            showFeedback('Göktürk applied to game text!', 'success');
        } else {
            // Fallback to client-side conversion
            const converted = transliterate(text);
            gameTextDisplay.textContent = converted;
            showFeedback('Göktürk applied to game text!', 'success');
        }
    } catch (error) {
        console.error('API error, using fallback:', error);
        const converted = transliterate(text);
        gameTextDisplay.textContent = converted;
        showFeedback('Göktürk applied to game text!', 'success');
    }
});

resetGameBtn.addEventListener('click', () => {
    gameTextDisplay.textContent = originalGameText;
    showFeedback('Game text reset!', 'success');
});

// Enhanced IME features
let imeActive = true;

document.addEventListener('keydown', (e) => {
    if (!imeActive) return;
    
    // Alt key combinations for diacritics
    if (e.altKey && !e.ctrlKey && !e.shiftKey) {
        const activeElement = document.activeElement;
        if (activeElement && (activeElement.tagName === 'TEXTAREA' || activeElement.contentEditable === 'true')) {
            e.preventDefault();
            
            let diacritic = '';
            switch (e.key.toLowerCase()) {
                case 'e':
                    diacritic = '\u0304'; // macron
                    break;
                case 'i':
                    diacritic = '\u0307'; // dot
                    break;
                case 'o':
                    diacritic = '\u0308'; // diaeresis
                    break;
                case 'd':
                    diacritic = '\u0331'; // macron below
                    break;
            }
            
            if (diacritic) {
                const selection = window.getSelection();
                if (selection.rangeCount > 0) {
                    const range = selection.getRangeAt(0);
                    const textNode = document.createTextNode(diacritic);
                    range.insertNode(textNode);
                    range.setStartAfter(textNode);
                    range.setEndAfter(textNode);
                    selection.removeAllRanges();
                    selection.addRange(range);
                }
            }
        }
    }
});

// IME status toggle
function toggleIME() {
    imeActive = !imeActive;
    const statusIndicator = document.querySelector('.status-indicator');
    const statusText = document.querySelector('.status-text');
    
    if (imeActive) {
        statusIndicator.textContent = 'Active';
        statusIndicator.className = 'status-indicator active';
        statusText.textContent = 'IME features enabled';
    } else {
        statusIndicator.textContent = 'Inactive';
        statusIndicator.className = 'status-indicator inactive';
        statusText.textContent = 'IME features disabled';
    }
}

// Add IME toggle to status indicator
document.querySelector('.ime-status').addEventListener('click', toggleIME);

// Enhanced PUA mapping toggle function
function togglePUAMapping() {
    // This function would switch between PUA and fallback mappings
    // For now, we'll use fallback mappings as they're more widely supported
    showFeedback('PUA mapping toggle not yet implemented', 'error');
}

// Add PUA toggle event listener if the element exists
const puaToggle = document.querySelector('.pua-toggle');
if (puaToggle) {
    puaToggle.addEventListener('click', togglePUAMapping);
}

// Download cheatsheet functionality
const downloadCheatsheetBtn = document.getElementById('download-cheatsheet');

downloadCheatsheetBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/docs/yeni-gokturk-cheatsheet.pdf');
        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'yeni-gokturk-cheatsheet.pdf';
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
            showFeedback('Cheat sheet downloaded successfully!', 'success');
        } else {
            showFeedback('Failed to download cheat sheet', 'error');
        }
    } catch (error) {
        console.error('Download error:', error);
        showFeedback('Failed to download cheat sheet', 'error');
    }
});

// PDF Preview Modal
const pdfModal = document.getElementById('pdf-modal');
const previewCheatsheetBtn = document.getElementById('preview-cheatsheet');
const closeModal = document.querySelector('.close');

previewCheatsheetBtn.addEventListener('click', () => {
    pdfModal.style.display = 'block';
    document.body.style.overflow = 'hidden'; // Prevent background scrolling
});

closeModal.addEventListener('click', () => {
    pdfModal.style.display = 'none';
    document.body.style.overflow = 'auto'; // Restore scrolling
});

// Close modal when clicking outside
window.addEventListener('click', (event) => {
    if (event.target === pdfModal) {
        pdfModal.style.display = 'none';
        document.body.style.overflow = 'auto';
    }
});

// Close modal with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && pdfModal.style.display === 'block') {
        pdfModal.style.display = 'none';
        document.body.style.overflow = 'auto';
    }
}); 