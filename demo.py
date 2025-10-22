#!/usr/bin/env python3
"""
Demo script for Emotion Detection System
This script demonstrates the capabilities of the emotion detection system
with various test cases and examples.
"""

import requests
import json
import time
from emotion_detector import EmotionDetector

def test_direct_model():
    """Test the emotion detector model directly."""
    print("=" * 60)
    print("TESTING EMOTION DETECTOR MODEL DIRECTLY")
    print("=" * 60)
    
    detector = EmotionDetector()
    
    test_cases = [
        "I am so happy today! This is amazing!",
        "I feel really sad and lonely right now.",
        "This makes me so angry! I can't believe it!",
        "I'm scared and worried about what might happen.",
        "Wow! I didn't see that coming at all!",
        "That's disgusting! I can't stand it!",
        "I love spending time with my family and friends.",
        "The news about the accident made me feel terrible.",
        "I'm furious about this unfair treatment!",
        "I'm anxious about the upcoming exam.",
        "What a pleasant surprise! I wasn't expecting this!",
        "The smell of rotten food makes me feel sick.",
        "I'm feeling neutral about this situation.",
        "Mixed emotions: I'm happy but also a bit worried.",
        "This is absolutely fantastic! I'm over the moon!"
    ]
    
    for i, text in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print(f"Text: {text}")
        
        result = detector.detect_emotion(text)
        
        print(f"Detected Emotion: {result['emotion']}")
        print(f"Confidence: {result['confidence']:.3f}")
        print(f"Description: {detector.get_emotion_description(result['emotion'])}")
        
        # Show all emotion scores
        print("All emotion scores:")
        for emotion, score in result['all_emotions'].items():
            print(f"  {emotion}: {score:.3f}")
        
        print("-" * 40)

def test_api_endpoints():
    """Test the Flask API endpoints."""
    print("\n" + "=" * 60)
    print("TESTING FLASK API ENDPOINTS")
    print("=" * 60)
    
    base_url = "http://localhost:5000"
    
    # Test health check
    print("\n1. Testing Health Check:")
    try:
        response = requests.get(f"{base_url}/api/health")
        if response.status_code == 200:
            print("✓ Health check passed")
            print(f"Response: {response.json()}")
        else:
            print(f"✗ Health check failed: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to API. Make sure the Flask app is running.")
        return
    
    # Test emotion categories
    print("\n2. Testing Emotion Categories:")
    try:
        response = requests.get(f"{base_url}/api/emotions")
        if response.status_code == 200:
            print("✓ Emotion categories retrieved")
            data = response.json()
            print(f"Available emotions: {data['emotions']}")
        else:
            print(f"✗ Failed to get emotion categories: {response.status_code}")
    except Exception as e:
        print(f"✗ Error getting emotion categories: {e}")
    
    # Test single emotion detection
    print("\n3. Testing Single Emotion Detection:")
    test_texts = [
        "I am absolutely thrilled about this opportunity!",
        "I'm feeling down and depressed today.",
        "This situation makes me furious!",
        "I'm terrified about what might happen next.",
        "What an unexpected turn of events!",
        "This is absolutely revolting!"
    ]
    
    for i, text in enumerate(test_texts, 1):
        print(f"\nTest {i}: {text}")
        try:
            response = requests.post(
                f"{base_url}/api/detect",
                json={"text": text},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✓ Detected: {result['emotion']} (Confidence: {result['confidence']:.3f})")
                print(f"  Description: {result['description']}")
            else:
                print(f"✗ Error: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"✗ Exception: {e}")
    
    # Test batch emotion detection
    print("\n4. Testing Batch Emotion Detection:")
    batch_texts = [
        "I love this new song!",
        "I'm so disappointed with the results.",
        "This is outrageous!",
        "I'm nervous about the presentation.",
        "What a wonderful surprise!",
        "That's absolutely disgusting!"
    ]
    
    try:
        response = requests.post(
            f"{base_url}/api/detect/batch",
            json={"texts": batch_texts},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Batch processing completed for {result['count']} texts")
            
            for i, text_result in enumerate(result['results']):
                print(f"  Text {i+1}: {batch_texts[i]}")
                print(f"    Emotion: {text_result['emotion']} (Confidence: {text_result['confidence']:.3f})")
        else:
            print(f"✗ Batch processing failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"✗ Batch processing exception: {e}")

def test_edge_cases():
    """Test edge cases and error handling."""
    print("\n" + "=" * 60)
    print("TESTING EDGE CASES AND ERROR HANDLING")
    print("=" * 60)
    
    detector = EmotionDetector()
    
    edge_cases = [
        "",  # Empty string
        "   ",  # Whitespace only
        "a",  # Single character
        "!" * 100,  # Repeated punctuation
        "123456789",  # Numbers only
        "😀😢😠😨😲🤢",  # Emojis only
        "This is a very long text. " * 50,  # Very long text
        "Mixed languages: Hola, I am happy! Bonjour!",  # Mixed languages
        "UPPERCASE TEXT WITH EXCLAMATION MARKS!!!",  # All caps
        "lowercase text with periods...",  # All lowercase
    ]
    
    for i, text in enumerate(edge_cases, 1):
        print(f"\nEdge Case {i}: '{text[:50]}{'...' if len(text) > 50 else ''}'")
        
        result = detector.detect_emotion(text)
        
        print(f"Detected Emotion: {result['emotion']}")
        print(f"Confidence: {result['confidence']:.3f}")
        
        if result['emotion'] == 'error':
            print("✗ Error detected in processing")
        else:
            print("✓ Processed successfully")

def performance_test():
    """Test performance with multiple requests."""
    print("\n" + "=" * 60)
    print("PERFORMANCE TESTING")
    print("=" * 60)
    
    detector = EmotionDetector()
    
    test_text = "I am feeling very happy and excited about this new project!"
    
    # Test single request time
    start_time = time.time()
    result = detector.detect_emotion(test_text)
    single_time = time.time() - start_time
    
    print(f"Single request time: {single_time:.3f} seconds")
    print(f"Detected emotion: {result['emotion']} (Confidence: {result['confidence']:.3f})")
    
    # Test batch processing time
    batch_texts = [test_text] * 10
    start_time = time.time()
    batch_results = detector.detect_emotions_batch(batch_texts)
    batch_time = time.time() - start_time
    
    print(f"Batch processing (10 texts) time: {batch_time:.3f} seconds")
    print(f"Average time per text: {batch_time/10:.3f} seconds")

def main():
    """Run all tests."""
    print("EMOTION DETECTION SYSTEM - COMPREHENSIVE TESTING")
    print("=" * 60)
    
    # Test direct model
    test_direct_model()
    
    # Test API endpoints (only if server is running)
    test_api_endpoints()
    
    # Test edge cases
    test_edge_cases()
    
    # Performance test
    performance_test()
    
    print("\n" + "=" * 60)
    print("ALL TESTS COMPLETED")
    print("=" * 60)
    print("\nTo run the web application:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run the Flask app: python app.py")
    print("3. Open your browser: http://localhost:5000")

if __name__ == "__main__":
    main()
