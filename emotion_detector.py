"""
Emotion Detection Application using Watson NLP Library
"""

from ibm_watson import NaturalLanguageUnderstandingV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson.natural_language_understanding_v1 import Features, EmotionOptions
import json


def emotion_detector(text_to_analyze):
    """
    Detects emotions in the given text using Watson NLP library.
    
    Args:
        text_to_analyze (str): The text to analyze for emotions
        
    Returns:
        dict: A dictionary containing emotion scores or None if error occurs
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return None
    
    # Watson NLP service setup
    api_key = "your_api_key_here"  # Replace with actual API key
    service_url = "your_service_url_here"  # Replace with actual service URL
    
    try:
        authenticator = IAMAuthenticator(api_key)
        natural_language_understanding = NaturalLanguageUnderstandingV1(
            version='2022-04-07',
            authenticator=authenticator
        )
        natural_language_understanding.set_service_url(service_url)
        
        response = natural_language_understanding.analyze(
            text=text_to_analyze,
            features=Features(emotion=EmotionOptions())
        ).get_result()
        
        # Extract emotion scores
        if 'emotion' in response and 'document' in response['emotion']:
            emotions = response['emotion']['document']['emotion']
            return emotions
        
        return None
        
    except Exception as e:
        print(f"Error occurred during emotion detection: {e}")
        return None


def emotion_predictor(text_to_analyze):
    """
    Predicts emotions and returns formatted output.
    
    Args:
        text_to_analyze (str): The text to analyze for emotions
        
    Returns:
        dict: Formatted emotion prediction results
    """
    emotions = emotion_detector(text_to_analyze)
    
    if emotions is None:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    # Find dominant emotion
    dominant_emotion = max(emotions, key=emotions.get)
    
    # Format the output
    formatted_output = {
        'anger': emotions['anger'],
        'disgust': emotions['disgust'],
        'fear': emotions['fear'],
        'joy': emotions['joy'],
        'sadness': emotions['sadness'],
        'dominant_emotion': dominant_emotion
    }
    
    return formatted_output


if __name__ == "__main__":
    # Test the function
    test_text = "I am so happy and excited about this project!"
    result = emotion_predictor(test_text)
    print(json.dumps(result, indent=2))
