#!/usr/bin/env python3
"""
OCR Screenshot Analysis Script
Extracts text from competitor product screenshots using macOS Vision framework
"""

import os
import glob
from pathlib import Path

try:
    # Try using macOS Vision framework via PyObjC
    import Vision
    import Quartz
    from Foundation import NSURL
    HAS_VISION = True
except ImportError:
    HAS_VISION = False
    print("Vision framework not available, will use basic analysis")

def analyze_screenshot_basic(filepath):
    """Basic image analysis without OCR"""
    from PIL import Image
    img = Image.open(filepath)
    return {
        'file': Path(filepath).name,
        'dimensions': f"{img.size[0]}x{img.size[1]}",
        'mode': img.mode
    }

def ocr_image_vision(filepath):
    """Use macOS Vision framework for OCR"""
    if not HAS_VISION:
        return None
    
    try:
        url = NSURL.fileURLWithPath_(filepath)
        request = Vision.VNRecognizeTextRequest.alloc().init()
        request.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
        request.setUsesLanguageCorrection_(True)
        
        handler = Vision.VNImageRequestHandler.alloc().initWithURL_options_(url, None)
        success = handler.performRequests_error_([request], None)
        
        if success[0]:
            results = request.results()
            text_lines = []
            for observation in results:
                text_lines.append(observation.text())
            return '\n'.join(text_lines)
    except Exception as e:
        print(f"Vision OCR error: {e}")
        return None

def main():
    screenshots_dir = Path(__file__).parent
    png_files = sorted(screenshots_dir.glob("screenshot_*.png"))
    
    print(f"Found {len(png_files)} screenshots\n")
    print("="*80)
    
    for i, filepath in enumerate(png_files, 1):
        print(f"\n[{i}/{len(png_files)}] {filepath.name}")
        print("-"*80)
        
        # Basic analysis
        info = analyze_screenshot_basic(filepath)
        print(f"Dimensions: {info['dimensions']}")
        
        # Try OCR
        if HAS_VISION:
            text = ocr_image_vision(str(filepath))
            if text:
                print(f"\nExtracted Text:\n{text[:500]}...")  # First 500 chars
        else:
            print("(OCR not available - install PyObjC: pip install pyobjc-framework-Vision)")
        
        print("="*80)

if __name__ == "__main__":
    main()
