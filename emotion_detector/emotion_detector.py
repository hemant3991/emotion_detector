"""
Emotion Detection Application using Rule-Based Approach (Free)
"""

import re
import json


def emotion_detector(text_to_analyze):
    """
    Detects emotions in the given text using rule-based analysis.
    
    Args:
        text_to_analyze (str): The text to analyze for emotions
        
    Returns:
        dict: A dictionary containing emotion scores or None if error occurs
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return None
    
    try:
        # Define emotion keywords with weights
        emotion_keywords = {
            'joy': {
                'happy': 0.9, 'excited': 0.8, 'wonderful': 0.9, 'great': 0.7, 
                'amazing': 0.8, 'fantastic': 0.9, 'love': 0.8, 'joy': 0.9,
                'delighted': 0.8, 'pleased': 0.7, 'cheerful': 0.8, 'glad': 0.7,
                'smile': 0.6, 'laugh': 0.7, 'celebrate': 0.8, 'thrilled': 0.9
            },
            'anger': {
                'angry': 0.9, 'furious': 0.9, 'mad': 0.8, 'annoyed': 0.7,
                'irritated': 0.6, 'frustrated': 0.7, 'rage': 0.9, 'outraged': 0.8,
                'resentful': 0.7, 'hostile': 0.8, 'bitter': 0.7, 'infuriated': 0.9
            },
            'sadness': {
                'sad': 0.9, 'depressed': 0.9, 'heartbroken': 0.9, 'miserable': 0.8,
                'grief': 0.9, 'sorrow': 0.8, 'melancholy': 0.7, 'despair': 0.8,
                'tears': 0.7, 'crying': 0.8, 'lonely': 0.7, 'disappointed': 0.6
            },
            'fear': {
                'afraid': 0.8, 'terrified': 0.9, 'scared': 0.8, 'fear': 0.9,
                'anxious': 0.7, 'worried': 0.6, 'nervous': 0.7, 'panic': 0.9,
                'dread': 0.8, 'phobia': 0.8, 'apprehensive': 0.7, 'frightened': 0.8
            },
            'disgust': {
                'disgusted': 0.9, 'revolted': 0.8, 'repulsed': 0.8, 'sick': 0.7,
                'nauseated': 0.8, 'appalled': 0.7, 'horrified': 0.8, 'disgusting': 0.9,
                'gross': 0.6, 'awful': 0.7, 'terrible': 0.6, 'vile': 0.8
            }
        }
        
        # Initialize emotion scores
        emotion_scores = {
            'anger': 0.0,
            'disgust': 0.0,
            'fear': 0.0,
            'joy': 0.0,
            'sadness': 0.0
        }
        
        # Convert text to lowercase and split into words
        text_lower = text_to_analyze.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        
        # Calculate emotion scores based on keyword matches
        for word in words:
            for emotion, keywords in emotion_keywords.items():
                if word in keywords:
                    emotion_scores[emotion] += keywords[word]
        
        # Add intensity modifiers
        intensity_modifiers = {
            'very': 1.5, 'extremely': 2.0, 'really': 1.3, 'so': 1.4,
            'absolutely': 2.0, 'completely': 1.8, 'totally': 1.6,
            'slightly': 0.7, 'somewhat': 0.8, 'a bit': 0.6, 'kinda': 0.7
        }
        
        # Check for intensity modifiers in the text
        for modifier, multiplier in intensity_modifiers.items():
            if modifier in text_lower:
                for emotion in emotion_scores:
                    if emotion_scores[emotion] > 0:
                        emotion_scores[emotion] *= multiplier
        
        # Normalize scores to ensure they sum to 1.0
        total_score = sum(emotion_scores.values())
        if total_score > 0:
            for emotion in emotion_scores:
                emotion_scores[emotion] = emotion_scores[emotion] / total_score
        else:
            # If no emotion keywords found, assign neutral distribution
            for emotion in emotion_scores:
                emotion_scores[emotion] = 0.2
        
        return emotion_scores
        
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
        'anger': round(emotions['anger'], 4),
        'disgust': round(emotions['disgust'], 4),
        'fear': round(emotions['fear'], 4),
        'joy': round(emotions['joy'], 4),
        'sadness': round(emotions['sadness'], 4),
        'dominant_emotion': dominant_emotion
    }
    
    return formatted_output


if __name__ == "__main__":
    # Test the function
    test_text = "I am so happy and excited about this project!"
    result = emotion_predictor(test_text)
    print(json.dumps(result, indent=2))
