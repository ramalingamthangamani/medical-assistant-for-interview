"""
Quick test for ElevenLabs Speech-to-Text functionality
"""
import sys
import os
import requests
import logging

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.config import AppConfig

def test_speech_to_text_api():
    """Test ElevenLabs Speech-to-Text API directly"""
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    try:
        # Load configuration
        config = AppConfig.load()
        
        if not config.elevenlabs_api_key:
            logger.error("ElevenLabs API key not found")
            return False
        
        logger.info(f"Testing with API key: {config.elevenlabs_api_key[:20]}...")
        
        # Test speech-to-text endpoint
        url = "https://api.elevenlabs.io/v1/speech-to-text"
        headers = {
            "xi-api-key": config.elevenlabs_api_key,
        }
        
        # Create form data with model_id
        data = {
            'model_id': 'eleven_multilingual_v2'
        }
        
        # Create a small test audio file (WAV format)
        test_audio = b'\x00' * 1024  # Simple silence
        files = {
            'audio': ('test.wav', test_audio, 'audio/wav')
        }
        
        # Test the endpoint
        response = requests.post(
            url,
            headers=headers,
            data=data,
            files=files,
            timeout=10
        )
        
        logger.info(f"Response status: {response.status_code}")
        logger.info(f"Response: {response.text}")
        
        if response.status_code == 200:
            logger.info("✅ Speech-to-Text API is working!")
            return True
        elif response.status_code == 400:
            logger.info("✅ Speech-to-Text API is accessible (expected 400 for invalid audio)")
            return True
        else:
            logger.error(f"❌ Speech-to-Text API failed: {response.status_code}")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error testing Speech-to-Text: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing ElevenLabs Speech-to-Text API...")
    test_speech_to_text_api()
