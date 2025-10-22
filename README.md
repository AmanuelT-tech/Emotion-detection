# Emotion Detection Project

A text-based emotion detection system using Natural Language Processing (NLP) to classify emotions in text.

## Features

- **Multi-emotion Classification**: Detects 6 different emotions (joy, sadness, anger, fear, surprise, disgust)
- **Real-time Processing**: Fast emotion detection using pre-trained transformer models
- **Web Interface**: User-friendly web application for text input
- **Confidence Scores**: Shows confidence levels for each emotion prediction
- **Visualization**: Interactive charts and graphs for emotion analysis
- **API Endpoint**: RESTful API for integration with other applications

## Installation

1. Install Python 3.8 or higher
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your browser and go to `http://localhost:5000`

3. Enter text in the input field and click "Detect Emotion"

## API Usage

Send a POST request to `/api/detect` with JSON data:
```json
{
    "text": "I am so happy today!"
}
```

Response:
```json
{
    "emotion": "joy",
    "confidence": 0.95,
    "all_emotions": {
        "joy": 0.95,
        "sadness": 0.02,
        "anger": 0.01,
        "fear": 0.01,
        "surprise": 0.01,
        "disgust": 0.00
    }
}
```

## Emotion Categories

- **Joy**: Happiness, excitement, contentment
- **Sadness**: Grief, melancholy, disappointment
- **Anger**: Rage, frustration, irritation
- **Fear**: Anxiety, worry, terror
- **Surprise**: Shock, amazement, astonishment
- **Disgust**: Revulsion, contempt, aversion
