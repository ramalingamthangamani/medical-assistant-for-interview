# 🚀 Medical Assistant Setup Guide

This guide will help you set up the Medical Assistant application quickly and easily.

## 📋 Prerequisites

Before you begin, make sure you have:

- **Windows 10/11** (tested on Windows)
- **Python 3.8 or higher**
- **Microphone access** (for voice recognition)
- **Internet connection** (for AI API calls)
- **Google Gemini API key** (free tier available)

## 🔧 Step-by-Step Setup

### Step 1: Install Python

1. **Download Python** from [python.org](https://www.python.org/downloads/)
2. **Run the installer** and make sure to check "Add Python to PATH"
3. **Verify installation** by opening Command Prompt and running:
   ```bash
   python --version
   ```

### Step 2: Download the Application

1. **Download or clone** the Medical Assistant project
2. **Extract** the files to a folder of your choice
3. **Open Command Prompt** in the project folder

### Step 3: Install Dependencies

Run the following command to install all required packages:

```bash
pip install -r requirements.txt
```

### Step 4: Get API Keys

#### Google Gemini API Key (Required)

1. **Visit** [Google AI Studio](https://makersuite.google.com/app/apikey)
2. **Sign in** with your Google account
3. **Create a new API key**
4. **Copy the key** (you'll need it in the next step)

#### ElevenLabs API Key (Optional - For Enhanced Voice Recognition)

1. **Visit** [ElevenLabs](https://elevenlabs.io/)
2. **Sign up** for an account
3. **Get your API key** from your dashboard
4. **Copy the key** for enhanced voice-to-text when listening to other users

### Step 5: Configure API Keys

Choose one of these methods:

#### Method A: Environment Variable (Recommended)

1. **Open Command Prompt** as Administrator
2. **Set the API keys**:
   ```bash
   set GEMINI_API_KEY=your_gemini_api_key_here
   set ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
   ```
3. **Verify** they're set:
   ```bash
   echo %GEMINI_API_KEY%
   echo %ELEVENLABS_API_KEY%
   ```

#### Method B: Config File

1. **Create** a file named `config.json` in the project folder
2. **Add** your configuration:
   ```json
   {
       "api_key": "your_gemini_api_key_here",
       "model_name": "gemini-1.5-flash",
       "theme": "medical",
       "window_width": 1000,
       "window_height": 800,
       "elevenlabs": {
           "api_key": "your_elevenlabs_api_key_here",
           "voice_id": "21m00Tcm4TlvDq8ikWAM",
           "model": "eleven_multilingual_v2"
       }
   }
   ```

### Step 6: Test the Installation

Run the test script to verify everything is working:

```bash
python test_app.py
```

You should see all tests pass with green checkmarks.

### Step 7: Start the Application

#### Option A: Using the Batch File (Easiest)

1. **Double-click** `start_medical_assistant.bat`
2. The application will start automatically

#### Option B: Using Command Line

```bash
python main.py
```

## 🎯 Quick Start Guide

Once the application is running:

1. **🎤 Voice Mode**: Click "Start Listening" or press `Ctrl+Space`
2. **� Listen to Others**: Click "Listen to Other User" for enhanced voice-to-text from video calls
3. **�💬 Chat Mode**: Type questions in the chat input field
4. **📸 Screenshots**: Press `Shift+2` to capture medical images
5. **🤖 AI Analysis**: Get educational answers for medical questions

## 🔧 Troubleshooting

### Common Issues and Solutions

#### "Python is not recognized"

**Solution**: 
- Reinstall Python and check "Add Python to PATH"
- Or add Python manually to your system PATH

#### "pip is not recognized"

**Solution**:
- Install pip: `python -m ensurepip --upgrade`
- Or use: `python -m pip install -r requirements.txt`

#### "API key not found"

**Solution**:
- Set the environment variable: `set GEMINI_API_KEY=your_key`
- Or create a `config.json` file with your API key

#### "Could not understand audio"

**Solution**:
- Check microphone permissions in Windows settings
- Ensure microphone is not muted
- Speak clearly in a quiet environment

#### "Screenshot failed"

**Solution**:
- Run the application as Administrator
- Check screen capture permissions
- Close other applications that might be blocking

#### "Hotkeys not working"

**Solution**:
- Run as Administrator
- Check for conflicting applications
- Verify keyboard permissions

### Performance Issues

#### Slow Response Times

**Solutions**:
- Ensure stable internet connection
- Close unnecessary applications
- Use SSD storage if available
- Check system resources (CPU, RAM)

#### High Memory Usage

**Solutions**:
- Restart the application periodically
- Close other memory-intensive applications
- Check for memory leaks in logs

## 📊 System Requirements

### Minimum Requirements
- **OS**: Windows 10 (64-bit)
- **CPU**: Intel i3 or equivalent
- **RAM**: 4 GB
- **Storage**: 1 GB free space
- **Network**: Broadband internet connection

### Recommended Requirements
- **OS**: Windows 11 (64-bit)
- **CPU**: Intel i5 or equivalent
- **RAM**: 8 GB
- **Storage**: 2 GB free space (SSD preferred)
- **Network**: High-speed internet connection

## 🔒 Security Considerations

### API Key Security
- **Never share** your API key publicly
- **Use environment variables** instead of hardcoding
- **Rotate keys** periodically
- **Monitor usage** in Google AI Studio

### Data Privacy
- **No data is stored** on external servers (except API calls)
- **Screenshots are temporary** and cleaned up automatically
- **Logs are local** and contain no sensitive information

## 📞 Getting Help

### Before Asking for Help

1. **Check the logs** in the `logs/` folder
2. **Run the test script**: `python test_app.py`
3. **Verify your setup** using this guide
4. **Check system requirements**

### Support Resources

- **Documentation**: README.md file
- **Test Script**: `python test_app.py`
- **Logs**: Check `logs/` folder for error details
- **Configuration**: Verify `config.json` or environment variables

## 🎉 Success!

Once you see the Medical Assistant window with:
- ✅ "AI connection successful" message
- ✅ "Medical Assistant is ready!" message
- ✅ Modern UI with medical theme

You're ready to use the application for medical education!

---

**Need more help?** Check the main README.md file for detailed documentation and troubleshooting tips. 