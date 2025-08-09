# ElevenLabs Integration Guide for Medical Assistant

## Overview

This guide explains how to integrate ElevenLabs for faster voice-to-text processing in your Medical Assistant application, specifically for capturing and transcribing audio from other users (like in video calls).

## Features

✅ **Real-time voice-to-text** using ElevenLabs API  
✅ **System audio capture** for other users' speech  
✅ **Automatic fallback** to Google Speech Recognition  
✅ **Optimized for medical education** scenarios  
✅ **Background processing** with minimal UI blocking  

## Setup Steps

### 1. API Key Configuration

Your ElevenLabs API key has been configured in `config.json`:

```json
{
  "elevenlabs": {
    "api_key": "sk_5739454fe379ad505b499c0fb7893b02c908064d1c70cdf8",
    "voice_id": "21m00Tcm4TlvDq8ikWAM",
    "model": "eleven_multilingual_v2"
  }
}
```

### 2. Dependencies Installed

The following packages have been installed:
- `elevenlabs>=0.2.26` - ElevenLabs Python SDK
- `websockets>=11.0.3` - WebSocket support
- `requests>=2.31.0` - HTTP requests

### 3. System Audio Setup

For capturing other users' audio (video calls), ensure:

1. **Enable Stereo Mix** in Windows:
   - Right-click on speaker icon → Sounds
   - Recording tab → Right-click empty area → Show Disabled Devices
   - Enable "Stereo Mix" if available

2. **Audio Device Priority**:
   - The system prioritizes "Stereo Mix" devices
   - Falls back to available microphones
   - Lists all available devices in logs

### 4. Files Modified/Created

**New Files:**
- `src/elevenlabs_manager.py` - ElevenLabs integration manager
- `test_elevenlabs_integration.py` - Integration test script

**Modified Files:**
- `requirements.txt` - Added ElevenLabs dependencies
- `config.json` - Added ElevenLabs configuration
- `src/config.py` - Added ElevenLabs config support
- `src/speech_manager.py` - Integrated ElevenLabs with fallback
- `main.py` - Added ElevenLabs connection testing

## Usage

### In Your Application

The integration is automatic:

1. **Start the application**: `python main.py`
2. **Listen to other users**: Click "Listen to Other User" button
3. **Automatic selection**: Uses ElevenLabs if available, Google Speech Recognition as fallback

### Manual Testing

Run the test script:
```bash
python test_elevenlabs_integration.py
```

This will:
- Test API connection
- Check audio devices
- Optionally test real-time transcription

## API Key Permissions

Your current API key has limited permissions. For full functionality, ensure your ElevenLabs account has:

- ✅ Speech-to-Text access
- ⚠️ User info access (optional)
- ⚠️ Voice access (optional for TTS)

## Troubleshooting

### Connection Issues

If you see "401 Unauthorized":
1. Check API key validity
2. Verify account permissions
3. The system will automatically fall back to Google Speech Recognition

### Audio Capture Issues

If no system audio is captured:
1. Enable "Stereo Mix" in Windows audio settings
2. Check privacy settings for microphone access
3. Try running as administrator

### Performance Optimization

For best results:
- Use ElevenLabs for real-time transcription (faster)
- Google Speech Recognition as reliable fallback
- Audio is processed in 3-second chunks for optimal balance

## Integration Benefits

1. **Faster Processing**: ElevenLabs typically provides faster response times
2. **Better Accuracy**: Optimized for various audio qualities
3. **Seamless Fallback**: Automatic switching if ElevenLabs is unavailable
4. **Medical Context**: Optimized for medical education scenarios

## Code Structure

```
src/
├── elevenlabs_manager.py      # ElevenLabs API integration
├── speech_manager.py          # Main speech recognition coordinator  
├── config.py                  # Configuration management
└── ...

test_elevenlabs_integration.py # Integration testing
config.json                    # API keys and settings
```

## Next Steps

1. **Test with real audio**: Use the test script with actual speech
2. **Monitor performance**: Check logs for processing times
3. **Adjust settings**: Modify chunk sizes or processing intervals if needed
4. **Upgrade API**: Consider upgrading ElevenLabs plan for additional features

## Support

- Check logs in `logs/` directory for detailed error information
- Use test script to diagnose issues
- System automatically falls back to Google Speech Recognition if needed

---

**Your Medical Assistant is now ready with ElevenLabs integration for faster voice-to-text processing!** 🚀
