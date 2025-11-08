# Multimodal AI Assistant for Visually Impaired Users

A comprehensive AI assistant that integrates speech recognition, text-to-speech, and optical character recognition (OCR) to help visually impaired users interact with digital content more effectively.

## Features

🎤 **Speech Recognition**: Convert speech to text using Google's speech recognition
🔊 **Text-to-Speech**: Respond with natural voice synthesis
📷 **OCR Processing**: Extract text from uploaded images
♿ **Accessibility**: Large buttons, voice feedback, keyboard navigation
🌐 **Web Interface**: Simple, accessible HTML interface

## Quick Start

1. **Install Dependencies**:
   ```bash
   python setup.py
   ```

2. **Start the Assistant**:
   ```bash
   python app.py
   ```

3. **Open Browser**: Navigate to `http://localhost:5000`

## System Requirements

- **Python 3.7+**
- **Tesseract OCR** (for image text extraction)
- **Microphone** (for speech input)
- **Speakers/Headphones** (for audio output)

## Installation Details

### Windows
```bash
# Install Tesseract OCR
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
# Add to PATH or update app.py with installation path

# Install Python packages
pip install -r requirements.txt
```

### macOS
```bash
# Install Tesseract OCR
brew install tesseract

# Install Python packages
pip install -r requirements.txt
```

### Linux
```bash
# Install Tesseract OCR
sudo apt-get install tesseract-ocr

# Install Python packages
pip install -r requirements.txt
```

## Usage

### Voice Interaction
1. Click "Listen & Respond" button
2. Speak your question or command
3. Wait for the AI response (both text and voice)

### Image Text Extraction
1. Click "Upload Image" or drag & drop an image
2. The system extracts text using OCR
3. Extracted text is read aloud automatically

### Supported Commands
- **Greetings**: "Hello", "Hi"
- **Time**: "What time is it?"
- **Date**: "What's the date?"
- **Help**: "Help me" or "What can you do?"

## Accessibility Features

- **Large Buttons**: Easy to see and click
- **Voice Feedback**: All actions provide audio feedback
- **Keyboard Navigation**: Tab through interface elements
- **High Contrast**: Clear visual design
- **Screen Reader Compatible**: Semantic HTML structure

## Technical Architecture

```
Frontend (HTML/JS) ←→ Flask Backend ←→ AI Services
                                    ├── Speech Recognition
                                    ├── Text-to-Speech
                                    ├── OCR Processing
                                    └── Response Generation
```

## Customization

### Adding New Commands
Edit the `process_text()` method in `app.py`:

```python
def process_text(self, text):
    text_lower = text.lower()
    
    if "weather" in text_lower:
        return "Weather feature coming soon!"
    # Add more commands here
```

### Adjusting Voice Settings
Modify TTS parameters in `app.py`:

```python
tts_engine.setProperty('rate', 150)    # Speech rate
tts_engine.setProperty('volume', 0.9)  # Volume level
```

## Troubleshooting

### Common Issues

1. **"No module named 'speech_recognition'"**
   - Run: `pip install SpeechRecognition`

2. **"Tesseract not found"**
   - Install Tesseract OCR and add to PATH
   - Update `pytesseract.pytesseract.tesseract_cmd` in app.py

3. **Microphone not working**
   - Check microphone permissions
   - Install: `pip install pyaudio`

4. **No audio output**
   - Check system volume and speakers
   - Try: `pip install --upgrade pyttsx3`

## Future Enhancements

- Integration with advanced AI models (GPT, Claude)
- Multi-language support
- Weather and news APIs
- Calendar integration
- Voice commands for system control
- Mobile app version

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test accessibility features
5. Submit a pull request

## License

MIT License - Feel free to use and modify for your needs.

## Support

For issues or questions:
- Check the troubleshooting section
- Review system requirements
- Ensure all dependencies are installed correctly