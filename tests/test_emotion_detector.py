"""
Unit tests for emotion detector application using rule-based approach
"""

import unittest
import sys
import os

# Add the parent directory to the path to import the module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the module directly to avoid patching issues
import emotion_detector.emotion_detector as emotion_module
from emotion_detector.emotion_detector import emotion_predictor


class TestEmotionDetector(unittest.TestCase):
    """Test cases for emotion detector functions"""
    
    def test_emotion_detector_empty_text(self):
        """Test emotion detector with empty text"""
        result = emotion_module.emotion_detector("")
        self.assertIsNone(result)
        
        result = emotion_module.emotion_detector("   ")
        self.assertIsNone(result)
        
        result = emotion_module.emotion_detector(None)
        self.assertIsNone(result)
    
    def test_emotion_detector_none_input(self):
        """Test emotion detector with None input"""
        result = emotion_module.emotion_detector(None)
        self.assertIsNone(result)
    
    def test_emotion_detector_happy_text(self):
        """Test emotion detector with happy text"""
        result = emotion_module.emotion_detector("I am very happy and excited today!")
        
        self.assertIsNotNone(result)
        self.assertIn('joy', result)
        self.assertIn('anger', result)
        self.assertIn('fear', result)
        self.assertIn('sadness', result)
        self.assertIn('disgust', result)
        
        # Joy should be the dominant emotion
        self.assertGreater(result['joy'], result['anger'])
        self.assertGreater(result['joy'], result['fear'])
        self.assertGreater(result['joy'], result['sadness'])
        self.assertGreater(result['joy'], result['disgust'])
    
    def test_emotion_detector_angry_text(self):
        """Test emotion detector with angry text"""
        result = emotion_module.emotion_detector("I am absolutely furious and outraged!")
        
        self.assertIsNotNone(result)
        # Anger should be the dominant emotion
        self.assertGreater(result['anger'], result['joy'])
        self.assertGreater(result['anger'], result['fear'])
        self.assertGreater(result['anger'], result['sadness'])
        self.assertGreater(result['anger'], result['disgust'])
    
    def test_emotion_detector_sad_text(self):
        """Test emotion detector with sad text"""
        result = emotion_module.emotion_detector("I feel heartbroken and depressed.")
        
        self.assertIsNotNone(result)
        # Sadness should be the dominant emotion
        self.assertGreater(result['sadness'], result['joy'])
        self.assertGreater(result['sadness'], result['anger'])
        self.assertGreater(result['sadness'], result['fear'])
        self.assertGreater(result['sadness'], result['disgust'])
    
    def test_emotion_detector_fear_text(self):
        """Test emotion detector with fear text"""
        result = emotion_module.emotion_detector("I am terrified and scared about what might happen.")
        
        self.assertIsNotNone(result)
        # Fear should be the dominant emotion
        self.assertGreater(result['fear'], result['joy'])
        self.assertGreater(result['fear'], result['anger'])
        self.assertGreater(result['fear'], result['sadness'])
        self.assertGreater(result['fear'], result['disgust'])
    
    def test_emotion_detector_disgust_text(self):
        """Test emotion detector with disgust text"""
        result = emotion_module.emotion_detector("This is absolutely disgusting and revolting!")
        
        self.assertIsNotNone(result)
        # Disgust should be the dominant emotion
        self.assertGreater(result['disgust'], result['joy'])
        self.assertGreater(result['disgust'], result['anger'])
        self.assertGreater(result['disgust'], result['fear'])
        self.assertGreater(result['disgust'], result['sadness'])
    
    def test_emotion_detector_neutral_text(self):
        """Test emotion detector with neutral text"""
        result = emotion_module.emotion_detector("The weather is nice today.")
        
        self.assertIsNotNone(result)
        # Should have relatively balanced scores
        self.assertAlmostEqual(sum(result.values()), 1.0, places=4)
    
    def test_emotion_detector_intensity_modifiers(self):
        """Test emotion detector with intensity modifiers"""
        result1 = emotion_module.emotion_detector("I am happy")
        result2 = emotion_module.emotion_detector("I am very happy")
        
        self.assertIsNotNone(result1)
        self.assertIsNotNone(result2)
        # "Very happy" should have higher joy score than just "happy"
        self.assertGreater(result2['joy'], result1['joy'])
    
    def test_emotion_predictor_empty_text(self):
        """Test emotion predictor with empty text"""
        result = emotion_predictor("")
        
        expected = {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
        
        self.assertEqual(result, expected)
    
    def test_emotion_predictor_success(self):
        """Test emotion predictor with successful emotion detection"""
        result = emotion_predictor("I am extremely happy and excited today!")
        
        self.assertIsNotNone(result)
        self.assertIn('anger', result)
        self.assertIn('disgust', result)
        self.assertIn('fear', result)
        self.assertIn('joy', result)
        self.assertIn('sadness', result)
        self.assertIn('dominant_emotion', result)
        
        # Joy should be the dominant emotion
        self.assertEqual(result['dominant_emotion'], 'joy')
        
        # All scores should be rounded to 4 decimal places
        for emotion in ['anger', 'disgust', 'fear', 'joy', 'sadness']:
            self.assertIsInstance(result[emotion], float)
            self.assertEqual(len(str(result[emotion]).split('.')[-1]), 4)
    
    def test_emotion_predictor_no_emotions(self):
        """Test emotion predictor when emotion detector returns None"""
        result = emotion_predictor("")
        
        expected = {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
        
        self.assertEqual(result, expected)
    
    def test_emotion_scores_normalization(self):
        """Test that emotion scores are normalized to sum to 1.0"""
        result = emotion_module.emotion_detector("I am happy and sad at the same time")
        
        self.assertIsNotNone(result)
        # Scores should sum to 1.0
        total = sum(result.values())
        self.assertAlmostEqual(total, 1.0, places=4)


if __name__ == '__main__':
    unittest.main(verbosity=2)
