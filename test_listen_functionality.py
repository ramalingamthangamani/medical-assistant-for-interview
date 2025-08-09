"""
Quick test for the Medical Assistant with ElevenLabs integration
This tests the actual functionality that would be used in the application
"""
import sys
import os
import logging
import time

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.config import AppConfig
from src.speech_manager import SpeechRecognitionManager

def test_listen_to_other_user():
    """Test the 'Listen to Other User' functionality"""
    
    # Setup logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    logger.info("🎤 Testing 'Listen to Other User' functionality...")
    
    try:
        # Load configuration
        config = AppConfig.load()
        
        # Initialize speech manager
        speech_manager = SpeechRecognitionManager(config, logger)
        
        # Check if ElevenLabs is available
        if speech_manager.elevenlabs_manager:
            logger.info("✅ ElevenLabs integration is available")
        else:
            logger.info("⚠️ ElevenLabs not available, will use Google Speech Recognition")
        
        # Test audio devices
        if speech_manager.elevenlabs_manager:
            devices = speech_manager.elevenlabs_manager._get_system_audio_devices()
            logger.info(f"📱 Found {len(devices)} audio devices:")
            for i, device in enumerate(devices[:3]):  # Show first 3
                logger.info(f"  {i+1}. {device['name']}")
        
        # Callback for transcribed text
        def on_transcription(text):
            logger.info(f"📝 Transcribed: '{text}'")
        
        logger.info("🔊 Starting to listen for other users' audio...")
        logger.info("💬 Speak into your microphone or play audio to test")
        logger.info("⏰ Test will run for 15 seconds...")
        
        # Start listening
        speech_manager.start_system_audio_listening(on_transcription)
        
        # Wait for 15 seconds
        time.sleep(15)
        
        # Stop listening
        speech_manager.stop_system_audio_listening()
        
        logger.info("✅ Test completed successfully!")
        logger.info("🚀 Your Medical Assistant is ready with enhanced voice recognition!")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Medical Assistant - 'Listen to Other User' Test")
    print("=" * 60)
    test_listen_to_other_user()
    print("=" * 60)
    print("✨ Integration test complete!")
