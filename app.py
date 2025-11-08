from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import pyttsx3
import pytesseract
from PIL import Image
import io
import threading
import os

app = Flask(__name__)

# Initialize TTS engine
tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 150)
tts_engine.setProperty('volume', 0.9)

# Initialize speech recognizer
recognizer = sr.Recognizer()
try:
    microphone = sr.Microphone()
    MICROPHONE_AVAILABLE = True
except AttributeError:
    microphone = None
    MICROPHONE_AVAILABLE = False
    print("Warning: PyAudio not available. Speech recognition will be limited.")

# Configure pytesseract path
import platform
if platform.system() == 'Windows':
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class AIAssistant:
    def __init__(self):
        self.is_listening = False
    
    def speak(self, text):
        """Convert text to speech"""
        def _speak():
            tts_engine.say(text)
            tts_engine.runAndWait()
        
        thread = threading.Thread(target=_speak)
        thread.daemon = True
        thread.start()
    
    def listen(self):
        """Convert speech to text"""
        if not MICROPHONE_AVAILABLE:
            return "Microphone not available. Please install PyAudio for speech recognition."
        
        try:
            with microphone as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            with microphone as source:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            
            text = recognizer.recognize_google(audio)
            return text
        except sr.WaitTimeoutError:
            return "Timeout: No speech detected"
        except sr.UnknownValueError:
            return "Could not understand audio"
        except sr.RequestError as e:
            return f"Error with speech recognition service: {e}"
    
    def process_text(self, text):
        """Process user request and generate response"""
        text_lower = text.lower()
        
        if "hello" in text_lower or "hi" in text_lower:
            return "Hello! I'm your AI assistant. I can help you with speech recognition, reading text from images, and answering questions."
        elif "time" in text_lower:
            from datetime import datetime
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
        elif "date" in text_lower:
            from datetime import datetime
            current_date = datetime.now().strftime("%B %d, %Y")
            return f"Today's date is {current_date}"
        elif "help" in text_lower:
            return "I can help you with: speaking to me and getting responses, reading text from uploaded images, telling time and date. Just speak naturally or upload an image."
        else:
            return f"You said: {text}. I'm a basic assistant. For more complex queries, you might want to integrate with advanced AI services."
    
    def extract_text_from_image(self, image_file):
        """Extract text from image using OCR"""
        try:
            image = Image.open(io.BytesIO(image_file.read()))
            extracted_text = pytesseract.image_to_string(image)
            
            if extracted_text.strip():
                return extracted_text.strip()
            else:
                return "No text found in the image"
        except Exception as e:
            return f"Error processing image: {str(e)}"

# Initialize assistant
assistant = AIAssistant()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    text = data.get('text', '')
    assistant.speak(text)
    return jsonify({'status': 'speaking'})

@app.route('/listen', methods=['POST'])
def listen():
    try:
        text = assistant.listen()
        response = assistant.process_text(text)
        assistant.speak(response)
        return jsonify({
            'recognized_text': text,
            'response': response,
            'status': 'success'
        })
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        assistant.speak(error_msg)
        return jsonify({'error': error_msg, 'status': 'error'})

@app.route('/process_image', methods=['POST'])
def process_image():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded', 'status': 'error'})
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'error': 'No image selected', 'status': 'error'})
        
        extracted_text = assistant.extract_text_from_image(image_file)
        assistant.speak(f"Text extracted from image: {extracted_text}")
        
        return jsonify({
            'extracted_text': extracted_text,
            'status': 'success'
        })
    except Exception as e:
        error_msg = f"Error processing image: {str(e)}"
        assistant.speak(error_msg)
        return jsonify({'error': error_msg, 'status': 'error'})

if __name__ == '__main__':
    assistant.speak("AI Assistant is ready. Welcome!")
    app.run(debug=True, host='0.0.0.0', port=5000)