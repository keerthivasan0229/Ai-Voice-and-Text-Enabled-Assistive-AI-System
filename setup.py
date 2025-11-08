"""
Setup script for Multimodal AI Assistant
Run this to install dependencies and check system requirements
"""

import subprocess
import sys
import os

def install_requirements():
    """Install Python packages from requirements.txt"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    return True

def check_tesseract():
    """Check if Tesseract OCR is installed"""
    try:
        result = subprocess.run(["tesseract", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Tesseract OCR is installed!")
            return True
    except FileNotFoundError:
        pass
    
    print("❌ Tesseract OCR not found!")
    print("Please install Tesseract OCR:")
    print("Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
    print("Mac: brew install tesseract")
    print("Linux: sudo apt-get install tesseract-ocr")
    return False

def main():
    print("🚀 Setting up Multimodal AI Assistant...")
    print("=" * 50)
    
    # Install Python packages
    if not install_requirements():
        return
    
    # Check Tesseract
    tesseract_ok = check_tesseract()
    
    print("\n" + "=" * 50)
    if tesseract_ok:
        print("✅ Setup complete! Run 'python app.py' to start the assistant.")
    else:
        print("⚠️  Setup incomplete. Please install Tesseract OCR first.")
    
    print("\n📋 Usage:")
    print("1. Run: python app.py")
    print("2. Open: http://localhost:5000")
    print("3. Use voice commands or upload images!")

if __name__ == "__main__":
    main()