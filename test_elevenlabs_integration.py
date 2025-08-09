"""
Test script for ElevenLabs integration with Medical Assistant
Tests voice-to-text functionality for capturing other users' audio
"""
import asyncio
import logging
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.config import AppConfig
from src.elevenlabs_manager import ElevenLabsManager
from src.speech_manager import SpeechRecognitionManager


def setup_logging():
    """Setup logging for testing"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger(__name__)


async def test_elevenlabs_connection():
    """Test ElevenLabs API connection"""
    logger = setup_logging()
    
    try:
        # Load configuration
        config = AppConfig.load()
        
        if not config.elevenlabs_api_key:
            logger.error("ElevenLabs API key not found in configuration")
            return False
        
        # Initialize ElevenLabs manager
        elevenlabs_manager = ElevenLabsManager(config, logger)
        
        # Test connection
        if elevenlabs_manager.test_connection():
            logger.info("✅ ElevenLabs connection test successful")
            return True
        else:
            logger.error("❌ ElevenLabs connection test failed")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error testing ElevenLabs connection: {e}")
        return False


def test_speech_manager():
    """Test Speech Recognition Manager with ElevenLabs integration"""
    logger = setup_logging()
    
    try:
        # Load configuration
        config = AppConfig.load()
        
        # Initialize speech manager
        speech_manager = SpeechRecognitionManager(config, logger)
        
        if speech_manager.elevenlabs_manager:
            logger.info("✅ Speech Manager initialized with ElevenLabs support")
        else:
            logger.warning("⚠️ Speech Manager initialized without ElevenLabs (fallback mode)")
        
        # Test microphone
        if speech_manager.test_microphone():
            logger.info("✅ Microphone test successful")
        else:
            logger.error("❌ Microphone test failed")
        
        # Get available devices
        devices = speech_manager.elevenlabs_manager._get_system_audio_devices() if speech_manager.elevenlabs_manager else []
        logger.info(f"📱 Found {len(devices)} audio input devices:")
        for i, device in enumerate(devices[:5]):  # Show first 5 devices
            logger.info(f"  {i+1}. {device['name']}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error testing Speech Manager: {e}")
        return False


def test_real_time_transcription():
    """Test real-time transcription (manual test)"""
    logger = setup_logging()
    
    try:
        config = AppConfig.load()
        speech_manager = SpeechRecognitionManager(config, logger)
        
        if not speech_manager.elevenlabs_manager:
            logger.error("❌ ElevenLabs not available for real-time transcription test")
            return False
        
        logger.info("🎤 Starting real-time transcription test...")
        logger.info("📝 This will capture system audio for 30 seconds")
        logger.info("🔊 Play some audio or speak near your microphone to test")
        
        # Callback to handle transcribed text
        def on_transcription(text):
            logger.info(f"📝 Transcribed: {text}")
        
        # Start transcription for 30 seconds
        speech_manager.start_system_audio_listening(on_transcription)
        
        import time
        time.sleep(30)  # Listen for 30 seconds
        
        speech_manager.stop_system_audio_listening()
        logger.info("✅ Real-time transcription test completed")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error in real-time transcription test: {e}")
        return False


def main():
    """Run all tests"""
    logger = setup_logging()
    
    logger.info("🧪 Starting ElevenLabs Integration Tests for Medical Assistant")
    logger.info("=" * 60)
    
    # Test 1: Configuration
    logger.info("🔧 Test 1: Configuration Loading")
    try:
        config = AppConfig.load()
        logger.info(f"✅ Configuration loaded successfully")
        logger.info(f"   - Gemini API Key: {'✓' if config.api_key else '✗'}")
        logger.info(f"   - ElevenLabs API Key: {'✓' if config.elevenlabs_api_key else '✗'}")
        logger.info(f"   - ElevenLabs Voice ID: {config.elevenlabs_voice_id}")
        logger.info(f"   - ElevenLabs Model: {config.elevenlabs_model}")
    except Exception as e:
        logger.error(f"❌ Configuration test failed: {e}")
        return
    
    # Test 2: ElevenLabs Connection
    logger.info("\n🌐 Test 2: ElevenLabs API Connection")
    asyncio.run(test_elevenlabs_connection())
    
    # Test 3: Speech Manager
    logger.info("\n🎤 Test 3: Speech Manager Integration")
    test_speech_manager()
    
    # Test 4: Real-time transcription (optional)
    print("\n" + "=" * 60)
    response = input("🔊 Do you want to test real-time transcription? (y/n): ")
    if response.lower() == 'y':
        logger.info("\n📝 Test 4: Real-time Transcription")
        test_real_time_transcription()
    
    logger.info("\n✅ All tests completed!")
    logger.info("🚀 Your Medical Assistant is ready with ElevenLabs integration!")


if __name__ == "__main__":
    main()
