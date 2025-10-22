#!/usr/bin/env python3
"""
Setup script for Emotion Detection System
This script helps set up the environment and install dependencies.
"""

import subprocess
import sys
import os
import platform

def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    else:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True

def install_dependencies():
    """Install required dependencies."""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_directories():
    """Create necessary directories."""
    print("\nCreating directories...")
    directories = ["templates", "static/css", "static/js"]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created directory: {directory}")

def test_installation():
    """Test if the installation works."""
    print("\nTesting installation...")
    try:
        from emotion_detector import EmotionDetector
        detector = EmotionDetector()
        
        # Test with a simple text
        result = detector.detect_emotion("I am happy!")
        print(f"✅ Test successful! Detected emotion: {result['emotion']}")
        return True
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def show_usage_instructions():
    """Show usage instructions."""
    print("\n" + "="*60)
    print("SETUP COMPLETE! 🎉")
    print("="*60)
    print("\nTo run the Emotion Detection System:")
    print("\n1. Start the web application:")
    print("   python app.py")
    print("\n2. Open your browser and go to:")
    print("   http://localhost:5000")
    print("\n3. Run the demo script:")
    print("   python demo.py")
    print("\n4. API endpoints available:")
    print("   - POST /api/detect - Single text emotion detection")
    print("   - POST /api/detect/batch - Batch emotion detection")
    print("   - GET /api/emotions - Get available emotions")
    print("   - GET /api/health - Health check")
    print("\nExample API usage:")
    print('curl -X POST http://localhost:5000/api/detect \\')
    print('  -H "Content-Type: application/json" \\')
    print('  -d \'{"text": "I am so happy today!"}\'')
    print("\n" + "="*60)

def main():
    """Main setup function."""
    print("EMOTION DETECTION SYSTEM - SETUP")
    print("="*40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed! Please check the error messages above.")
        sys.exit(1)
    
    # Test installation
    if not test_installation():
        print("\n❌ Installation test failed! Please check the error messages above.")
        sys.exit(1)
    
    # Show usage instructions
    show_usage_instructions()

if __name__ == "__main__":
    main()
