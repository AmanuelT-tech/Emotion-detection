from flask import Flask, render_template, request, jsonify
from emotion_detector import EmotionDetector
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'emotion-detection-secret-key'

# Initialize emotion detector
logger.info("Initializing emotion detector...")
emotion_detector = EmotionDetector()

@app.route('/')
def index():
    """Main page with emotion detection interface."""
    return render_template('index.html')

@app.route('/api/detect', methods=['POST'])
def detect_emotion_api():
    """
    API endpoint for emotion detection.
    
    Expected JSON payload:
    {
        "text": "Your text here"
    }
    
    Returns:
    {
        "emotion": "detected_emotion",
        "confidence": 0.95,
        "all_emotions": {...},
        "description": "emotion description"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'Missing text field in request body'
            }), 400
        
        text = data['text']
        
        if not isinstance(text, str):
            return jsonify({
                'error': 'Text field must be a string'
            }), 400
        
        # Detect emotion
        result = emotion_detector.detect_emotion(text)
        
        # Add emotion description
        result['description'] = emotion_detector.get_emotion_description(result['emotion'])
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error in emotion detection API: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

@app.route('/api/detect/batch', methods=['POST'])
def detect_emotion_batch_api():
    """
    API endpoint for batch emotion detection.
    
    Expected JSON payload:
    {
        "texts": ["text1", "text2", "text3"]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({
                'error': 'Missing texts field in request body'
            }), 400
        
        texts = data['texts']
        
        if not isinstance(texts, list):
            return jsonify({
                'error': 'Texts field must be a list'
            }), 400
        
        if len(texts) > 100:  # Limit batch size
            return jsonify({
                'error': 'Maximum 100 texts allowed per batch'
            }), 400
        
        # Detect emotions for all texts
        results = emotion_detector.detect_emotions_batch(texts)
        
        # Add descriptions
        for result in results:
            result['description'] = emotion_detector.get_emotion_description(result['emotion'])
        
        return jsonify({
            'results': results,
            'count': len(results)
        })
        
    except Exception as e:
        logger.error(f"Error in batch emotion detection API: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

@app.route('/api/emotions', methods=['GET'])
def get_emotion_categories():
    """Get available emotion categories."""
    return jsonify({
        'emotions': list(emotion_detector.emotion_labels.values()),
        'descriptions': {
            emotion: emotion_detector.get_emotion_description(emotion)
            for emotion in emotion_detector.emotion_labels.values()
        }
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'model': emotion_detector.model_name,
        'device': str(emotion_detector.device)
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    logger.info("Starting Emotion Detection API server...")
    app.run(debug=True, host='0.0.0.0', port=5000)
