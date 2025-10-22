import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import numpy as np
from typing import Dict, List, Tuple
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmotionDetector:
    """
    A class for detecting emotions in text using pre-trained transformer models.
    """
    
    def __init__(self, model_name: str = "j-hartmann/emotion-english-distilroberta-base"):
        """
        Initialize the emotion detector with a pre-trained model.
        
        Args:
            model_name: Name of the pre-trained model to use
        """
        self.model_name = model_name
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # Load tokenizer and model
        logger.info(f"Loading model: {model_name}")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.model.to(self.device)
        self.model.eval()
        
        # Define emotion labels
        self.emotion_labels = {
            0: "joy",
            1: "sadness", 
            2: "anger",
            3: "fear",
            4: "surprise",
            5: "disgust"
        }
        
        logger.info("Emotion detector initialized successfully")
    
    def detect_emotion(self, text: str) -> Dict[str, any]:
        """
        Detect emotion in the given text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary containing emotion prediction and confidence scores
        """
        if not text.strip():
            return {
                "emotion": "neutral",
                "confidence": 0.0,
                "all_emotions": {label: 0.0 for label in self.emotion_labels.values()}
            }
        
        try:
            # Tokenize input text
            inputs = self.tokenizer(
                text, 
                return_tensors="pt", 
                truncation=True, 
                padding=True, 
                max_length=512
            )
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Get model predictions
            with torch.no_grad():
                outputs = self.model(**inputs)
                predictions = torch.nn.functional.softmax(outputs.logits, dim=-1)
                predictions = predictions.cpu().numpy()[0]
            
            # Get emotion with highest confidence
            predicted_emotion_idx = np.argmax(predictions)
            predicted_emotion = self.emotion_labels[predicted_emotion_idx]
            confidence = float(predictions[predicted_emotion_idx])
            
            # Create results dictionary
            all_emotions = {
                self.emotion_labels[i]: float(predictions[i]) 
                for i in range(len(self.emotion_labels))
            }
            
            return {
                "emotion": predicted_emotion,
                "confidence": confidence,
                "all_emotions": all_emotions
            }
            
        except Exception as e:
            logger.error(f"Error detecting emotion: {str(e)}")
            return {
                "emotion": "error",
                "confidence": 0.0,
                "all_emotions": {label: 0.0 for label in self.emotion_labels.values()}
            }
    
    def detect_emotions_batch(self, texts: List[str]) -> List[Dict[str, any]]:
        """
        Detect emotions for multiple texts.
        
        Args:
            texts: List of input texts to analyze
            
        Returns:
            List of emotion detection results
        """
        results = []
        for text in texts:
            results.append(self.detect_emotion(text))
        return results
    
    def get_emotion_description(self, emotion: str) -> str:
        """
        Get a description of the detected emotion.
        
        Args:
            emotion: The detected emotion
            
        Returns:
            Description of the emotion
        """
        descriptions = {
            "joy": "A feeling of great pleasure and happiness",
            "sadness": "A feeling of sorrow, grief, or melancholy",
            "anger": "A strong feeling of displeasure, rage, or hostility",
            "fear": "An unpleasant feeling caused by the threat of danger",
            "surprise": "A feeling of astonishment or amazement",
            "disgust": "A feeling of revulsion or strong disapproval"
        }
        return descriptions.get(emotion, "Unknown emotion")

# Example usage and testing
if __name__ == "__main__":
    # Initialize detector
    detector = EmotionDetector()
    
    # Test examples
    test_texts = [
        "I am so happy today! This is amazing!",
        "I feel really sad and lonely right now.",
        "This makes me so angry! I can't believe it!",
        "I'm scared and worried about what might happen.",
        "Wow! I didn't see that coming at all!",
        "That's disgusting! I can't stand it!"
    ]
    
    print("Emotion Detection Test Results:")
    print("=" * 50)
    
    for text in test_texts:
        result = detector.detect_emotion(text)
        print(f"Text: {text}")
        print(f"Detected Emotion: {result['emotion']} (Confidence: {result['confidence']:.3f})")
        print(f"Description: {detector.get_emotion_description(result['emotion'])}")
        print("-" * 30)
