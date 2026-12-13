"""
Emotion Detection module using IBM Watson NLP.
"""

from ibm_watson import NaturalLanguageUnderstandingV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson.natural_language_understanding_v1 import EmotionsOptions
import os

# Load API key from environment variable
API_KEY = os.environ.get('WATSON_API_KEY')
SERVICE_URL = os.environ.get('WATSON_SERVICE_URL', 'https://api.us-south.natural-language-understanding.watson.cloud.ibm.com')

authenticator = IAMAuthenticator(API_KEY)
natural_language_understanding = NaturalLanguageUnderstandingV1(
    version='2022-04-07',
    authenticator=authenticator
)

natural_language_understanding.set_service_url(SERVICE_URL)


def emotion_detector(text_to_analyze):
    """
    Analyzes the emotions in the given text using IBM Watson NLP.
    
    Args:
        text_to_analyze (str): The text to analyze for emotions.
    
    Returns:
        dict: A dictionary containing emotion scores and dominant emotion.
    """
    if text_to_analyze is None or text_to_analyze.strip() == "":
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    try:
        response = natural_language_understanding.analyze(
            text=text_to_analyze,
            features=EmotionsOptions()
        ).get_result()
        
        emotions = response['emotions']
        emotion_scores = {emotion['name']: emotion['score'] for emotion in emotions}
        
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        
        return {
            'anger': emotion_scores.get('anger', 0),
            'disgust': emotion_scores.get('disgust', 0),
            'fear': emotion_scores.get('fear', 0),
            'joy': emotion_scores.get('joy', 0),
            'sadness': emotion_scores.get('sadness', 0),
            'dominant_emotion': dominant_emotion
        }
    except Exception as e:
        print(f"Error analyzing text: {e}")
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }