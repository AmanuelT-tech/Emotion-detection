#!/usr/bin/env python3
"""
Simple test script to verify the emotion detection system works correctly.
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from emotion_detector import EmotionDetector

def main():
    """Run basic tests."""
    print("🧪 Testing Emotion Detection System")
    print("=" * 40)
    
    try:
        # Initialize detector
        print("Initializing emotion detector...")
        detector = EmotionDetector()
        print("✅ Emotion detector initialized successfully!")
        
        # Test cases
        test_cases = [
            ("I am so happy today!", "joy"),
            ("I feel really sad.", "sadness"),
            ("This makes me angry!", "anger"),
            ("I'm scared!", "fear"),
            ("What a surprise!", "surprise"),
            ("That's disgusting!", "disgust")
        ]
        
        print("\nRunning test cases...")
        passed = 0
        total = len(test_cases)
        
        for text, expected_emotion in test_cases:
            result = detector.detect_emotion(text)
            detected_emotion = result['emotion']
            confidence = result['confidence']
            
            if detected_emotion == expected_emotion:
                print(f"✅ '{text}' -> {detected_emotion} (Confidence: {confidence:.3f})")
                passed += 1
            else:
                print(f"❌ '{text}' -> Expected: {expected_emotion}, Got: {detected_emotion}")
        
        print(f"\nTest Results: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All tests passed! The system is working correctly.")
            return True
        else:
            print("⚠️  Some tests failed. Check the results above.")
            return False
            
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
