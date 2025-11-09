#!/usr/bin/env python3
"""
Enhanced Flask server for the Yeni Göktürk Writing System frontend
Version: 2.0
Features: Enhanced Mapping, PUA Support, IME Features, Font Family Design
"""

from flask import Flask, send_from_directory, request, jsonify
import os
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main index page"""
    logger.info(f"Main page accessed at {datetime.now()}")
    return send_from_directory(app.root_path, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, images)"""
    if filename == 'favicon.ico':
        favicon_path = os.path.join(app.root_path, 'favicon.ico')
        if os.path.exists(favicon_path):
            return send_from_directory(app.root_path, 'favicon.ico')
        # Avoid noisy errors when the favicon is not present
        return ('', 204)

    # Security: Only serve files from current directory
    if '..' in filename or filename.startswith('/'):
        return "Access denied", 403
    
    # Check if file exists
    static_path = os.path.join(app.root_path, filename)
    if not os.path.exists(static_path):
        return "File not found", 404
    
    return send_from_directory(app.root_path, filename)

@app.route('/docs/<path:filename>')
def serve_docs(filename):
    """Serve documentation files from docs directory"""
    # Security: Only serve files from docs directory
    if '..' in filename or filename.startswith('/'):
        return "Access denied", 403
    
    docs_root = os.path.abspath(os.path.join(app.root_path, '..', 'docs'))
    docs_path = os.path.join(docs_root, filename)
    if not os.path.exists(docs_path):
        return "File not found", 404
    
    return send_from_directory(docs_root, filename)

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "version": "2.0",
        "features": [
            "Enhanced Mapping",
            "PUA Support", 
            "IME Features",
            "Font Family Design",
            "Learning Resources",
            "Pilot Project"
        ],
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/convert', methods=['POST'])
def convert_text():
    """API endpoint for text conversion"""
    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({"error": "No text provided"}), 400
        
        text = data['text']
        direction = data.get('direction', 'latin_to_gokturk')
        
        # Enhanced conversion logic with proper character mappings
        if direction == 'latin_to_gokturk':
            # Import the enhanced mapping with fallback for better display
            import sys
            import os
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
            from src.yenigokturk.enhanced_mapping import get_enhanced_transliteration
            converted = get_enhanced_transliteration(text, use_fallback=True)
            return jsonify({
                "original": text,
                "converted": converted,
                "direction": direction
            })
        else:
            # Reverse conversion
            import sys
            import os
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
            from src.yenigokturk.enhanced_mapping import get_enhanced_reverse_transliteration
            converted = get_enhanced_reverse_transliteration(text, use_fallback=True)
            return jsonify({
                "original": text,
                "converted": converted,
                "direction": direction
            })
            
    except Exception as e:
        logger.error(f"Conversion error: {str(e)}")
        return jsonify({"error": "Conversion failed"}), 500

@app.route('/api/features')
def get_features():
    """Get available features"""
    return jsonify({
        "features": {
            "enhanced_mapping": {
                "description": "Complete Latin to Göktürk conversion with PUA support",
                "pua_characters": ["f", "h", "j", "v", "z", "w"],
                "unicode_ranges": ["U+10C00-U+10C4F", "U+E000-U+E0FF"]
            },
            "ime_features": {
                "description": "Input method editor with single-key diacritics",
                "shortcuts": ["Ctrl+G", "Ctrl+Y", "Ctrl+T"],
                "direct_diacritics": ["Alt+E", "Alt+I", "Alt+O", "Alt+D"]
            },
            "font_family": {
                "description": "Complete font family with Regular, Bold, Italic, Mono",
                "styles": ["Regular", "Bold", "Italic", "Mono"],
                "weights": [400, 700, 400, 400]
            },
            "learning_resources": {
                "description": "Comprehensive learning materials",
                "resources": [
                    "A4 Learning Cheat Sheet",
                    "Interactive Tutorials", 
                    "Video Guides",
                    "Practice Exercises"
                ]
            },
            "pilot_project": {
                "description": "Indie video game integration",
                "target_games": [
                    "Historical Strategy Games",
                    "Fantasy RPGs",
                    "Educational Games",
                    "Visual Novels",
                    "Puzzle Games"
                ],
                "timeline": "6-month roadmap"
            }
        }
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    print("🌐 Yeni Göktürk Writing System - Enhanced Frontend Server")
    print("=" * 60)
    print("📱 Local: http://localhost:8081")
    print("🔧 API Health: http://localhost:8081/api/health")
    print("📚 Features: http://localhost:8081/api/features")
    print("🛑 Stop with Ctrl+C")
    print("=" * 60)
    print()
    
    try:
        app.run(debug=True, host='0.0.0.0', port=8081)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Server error: {str(e)}")
        logger.error(f"Server startup error: {str(e)}") 