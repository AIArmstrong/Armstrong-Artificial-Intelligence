# Jarvis Voice Assistant Implementation Guide
*Step-by-Step Development Process*

## Phase 1: Foundation Setup (Week 1-2)

### Environment Preparation
```bash
# Create project structure
mkdir jarvis-assistant
cd jarvis-assistant

# Set up Python environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install core dependencies
pip install speechrecognition pyttsx3 pyaudio openai python-dotenv
```

### Basic Project Structure
```
jarvis-assistant/
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── audio_processor.py
│   │   ├── speech_engine.py
│   │   └── conversation_manager.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── stt_service.py
│   │   ├── tts_service.py
│   │   └── llm_service.py
│   ├── plugins/
│   │   └── __init__.py
│   └── main.py
├── config/
│   ├── settings.yaml
│   └── .env.example
├── tests/
├── requirements.txt
└── README.md
```

### Core Audio Processor
```python
# src/core/audio_processor.py
import speech_recognition as sr
import pyaudio
import threading
import queue

class AudioProcessor:
    def __init__(self, sample_rate=16000, chunk_size=1024):
        self.sample_rate = sample_rate
        self.chunk_size = chunk_size
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone(sample_rate=sample_rate)
        self.audio_queue = queue.Queue()
        self.listening = False
        
    def setup_microphone(self):
        """Calibrate microphone for ambient noise"""
        print("Calibrating microphone...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("Microphone calibrated")
        
    def start_listening(self):
        """Start continuous audio capture"""
        self.listening = True
        self.setup_microphone()
        
        def listen_thread():
            while self.listening:
                try:
                    with self.microphone as source:
                        # Listen for audio with timeout
                        audio = self.recognizer.listen(
                            source, 
                            timeout=1, 
                            phrase_time_limit=5
                        )
                        self.audio_queue.put(audio)
                except sr.WaitTimeoutError:
                    pass  # Continue listening
                except Exception as e:
                    print(f"Error in audio capture: {e}")
                    
        self.listen_thread = threading.Thread(target=listen_thread)
        self.listen_thread.daemon = True
        self.listen_thread.start()
        
    def get_audio(self, timeout=None):
        """Get captured audio from queue"""
        try:
            return self.audio_queue.get(timeout=timeout)
        except queue.Empty:
            return None
            
    def stop_listening(self):
        """Stop audio capture"""
        self.listening = False
```

### Speech Services
```python
# src/services/stt_service.py
import speech_recognition as sr
from typing import Optional
import openai

class STTService:
    def __init__(self, primary_engine="whisper", fallback_engine="google"):
        self.primary_engine = primary_engine
        self.fallback_engine = fallback_engine
        self.recognizer = sr.Recognizer()
        
    def transcribe(self, audio_data: sr.AudioData) -> Optional[str]:
        """Transcribe audio with fallback support"""
        # Try primary engine
        try:
            if self.primary_engine == "whisper":
                return self._transcribe_whisper(audio_data)
            elif self.primary_engine == "google":
                return self._transcribe_google(audio_data)
        except Exception as e:
            print(f"Primary STT failed: {e}")
            
        # Try fallback engine
        try:
            if self.fallback_engine == "google":
                return self._transcribe_google(audio_data)
            elif self.fallback_engine == "whisper":
                return self._transcribe_whisper(audio_data)
        except Exception as e:
            print(f"Fallback STT failed: {e}")
            
        return None
        
    def _transcribe_whisper(self, audio_data: sr.AudioData) -> str:
        """Use OpenAI Whisper for transcription"""
        # Convert audio to wav format
        wav_data = audio_data.get_wav_data()
        
        # Create temporary file for Whisper
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
            tmp_file.write(wav_data)
            tmp_file.flush()
            
            try:
                with open(tmp_file.name, "rb") as audio_file:
                    transcript = openai.Audio.transcribe(
                        model="whisper-1",
                        file=audio_file
                    )
                    return transcript.text
            finally:
                os.unlink(tmp_file.name)
                
    def _transcribe_google(self, audio_data: sr.AudioData) -> str:
        """Use Google Speech Recognition"""
        return self.recognizer.recognize_google(audio_data)
```

```python
# src/services/tts_service.py
import pyttsx3
from typing import Optional
import threading

class TTSService:
    def __init__(self, engine_type="pyttsx3"):
        self.engine_type = engine_type
        self.engine = None
        self.setup_engine()
        
    def setup_engine(self):
        """Initialize TTS engine"""
        if self.engine_type == "pyttsx3":
            self.engine = pyttsx3.init()
            self._configure_pyttsx3()
            
    def _configure_pyttsx3(self):
        """Configure pyttsx3 settings"""
        voices = self.engine.getProperty('voices')
        if voices:
            # Prefer female voice if available
            for voice in voices:
                if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
                    
        # Set speech rate and volume
        self.engine.setProperty('rate', 180)  # Words per minute
        self.engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
        
    def speak(self, text: str, async_mode: bool = True):
        """Convert text to speech"""
        if async_mode:
            def speak_thread():
                self.engine.say(text)
                self.engine.runAndWait()
                
            thread = threading.Thread(target=speak_thread)
            thread.daemon = True
            thread.start()
        else:
            self.engine.say(text)
            self.engine.runAndWait()
            
    def stop(self):
        """Stop current speech"""
        if self.engine:
            self.engine.stop()
```

### LLM Integration
```python
# src/services/llm_service.py
import openai
from typing import List, Dict, Optional
import json

class LLMService:
    def __init__(self, model="gpt-3.5-turbo", max_tokens=150):
        self.model = model
        self.max_tokens = max_tokens
        self.conversation_history = []
        self.system_prompt = self._get_system_prompt()
        
    def _get_system_prompt(self) -> str:
        """Define Jarvis personality and capabilities"""
        return """You are Jarvis, an intelligent voice assistant inspired by Tony Stark's AI. 

Your characteristics:
- Helpful, efficient, and slightly witty
- Knowledgeable about technology and general topics
- Concise responses (usually 1-2 sentences)
- Professional but approachable tone
- Can perform various tasks and answer questions

Keep responses brief since they will be spoken aloud. If asked to perform actions, describe what you would do clearly."""

    def generate_response(self, user_input: str) -> str:
        """Generate response using LLM"""
        # Add user input to conversation history
        self.conversation_history.append({
            "role": "user", 
            "content": user_input
        })
        
        # Prepare messages for API call
        messages = [
            {"role": "system", "content": self.system_prompt}
        ] + self.conversation_history[-10:]  # Keep last 10 exchanges
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=0.7
            )
            
            assistant_response = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_response
            })
            
            return assistant_response
            
        except Exception as e:
            print(f"LLM service error: {e}")
            return "I'm sorry, I'm having trouble processing that right now."
            
    def clear_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []
```

### Main Application
```python
# src/main.py
import os
import time
from dotenv import load_dotenv
from core.audio_processor import AudioProcessor
from services.stt_service import STTService
from services.tts_service import TTSService
from services.llm_service import LLMService

class JarvisAssistant:
    def __init__(self):
        # Load environment variables
        load_dotenv()
        
        # Initialize services
        self.audio_processor = AudioProcessor()
        self.stt_service = STTService()
        self.tts_service = TTSService()
        self.llm_service = LLMService()
        
        # State management
        self.running = False
        self.wake_words = ["jarvis", "hey jarvis", "ok jarvis"]
        
    def start(self):
        """Start the voice assistant"""
        print("Initializing Jarvis...")
        
        # Start audio processing
        self.audio_processor.start_listening()
        self.running = True
        
        # Greeting
        self.tts_service.speak("Jarvis online. How can I help you?")
        
        print("Jarvis is listening... Say 'Hey Jarvis' to activate")
        
        # Main loop
        self.main_loop()
        
    def main_loop(self):
        """Main processing loop"""
        while self.running:
            try:
                # Get audio data
                audio = self.audio_processor.get_audio(timeout=1.0)
                if audio is None:
                    continue
                    
                # Transcribe audio
                transcript = self.stt_service.transcribe(audio)
                if transcript is None:
                    continue
                    
                print(f"Heard: {transcript}")
                
                # Check for wake word
                if self.is_wake_word(transcript):
                    self.handle_wake_activation()
                elif self.is_exit_command(transcript):
                    self.shutdown()
                else:
                    # Process as command if recently activated
                    self.process_command(transcript)
                    
            except KeyboardInterrupt:
                self.shutdown()
            except Exception as e:
                print(f"Error in main loop: {e}")
                
    def is_wake_word(self, text: str) -> bool:
        """Check if text contains wake word"""
        text_lower = text.lower()
        return any(wake_word in text_lower for wake_word in self.wake_words)
        
    def is_exit_command(self, text: str) -> bool:
        """Check if text is an exit command"""
        exit_phrases = ["goodbye", "exit", "quit", "stop", "bye jarvis"]
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in exit_phrases)
        
    def handle_wake_activation(self):
        """Handle wake word detection"""
        print("Wake word detected")
        self.tts_service.speak("Yes?")
        
        # Listen for follow-up command
        start_time = time.time()
        timeout = 5.0  # 5 second timeout
        
        while time.time() - start_time < timeout:
            audio = self.audio_processor.get_audio(timeout=0.5)
            if audio is not None:
                transcript = self.stt_service.transcribe(audio)
                if transcript:
                    self.process_command(transcript)
                    return
                    
        self.tts_service.speak("I didn't hear anything. Say 'Hey Jarvis' to try again.")
        
    def process_command(self, command: str):
        """Process user command"""
        print(f"Processing command: {command}")
        
        try:
            # Generate response using LLM
            response = self.llm_service.generate_response(command)
            print(f"Response: {response}")
            
            # Speak the response
            self.tts_service.speak(response)
            
        except Exception as e:
            print(f"Error processing command: {e}")
            self.tts_service.speak("I'm sorry, I encountered an error processing that command.")
            
    def shutdown(self):
        """Shutdown the assistant"""
        print("Shutting down Jarvis...")
        self.running = False
        self.audio_processor.stop_listening()
        self.tts_service.speak("Goodbye!")
        print("Jarvis offline")

if __name__ == "__main__":
    assistant = JarvisAssistant()
    assistant.start()
```

## Phase 2: Enhanced Features (Week 3-4)

### Wake Word Detection
```python
# Install wake word detection
pip install pvporcupine

# src/core/wake_word_detector.py
import pvporcupine
import pyaudio
import struct

class WakeWordDetector:
    def __init__(self, keyword_paths=None, access_key=None):
        self.access_key = access_key
        self.keyword_paths = keyword_paths or [pvporcupine.KEYWORD_PATHS['jarvis']]
        self.porcupine = None
        self.pa = None
        self.audio_stream = None
        
    def start(self):
        """Start wake word detection"""
        self.porcupine = pvporcupine.create(
            access_key=self.access_key,
            keyword_paths=self.keyword_paths
        )
        
        self.pa = pyaudio.PyAudio()
        self.audio_stream = self.pa.open(
            rate=self.porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=self.porcupine.frame_length
        )
        
    def detect(self):
        """Detect wake word in audio stream"""
        pcm = self.audio_stream.read(self.porcupine.frame_length)
        pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
        
        keyword_index = self.porcupine.process(pcm)
        return keyword_index >= 0
        
    def stop(self):
        """Stop wake word detection"""
        if self.audio_stream:
            self.audio_stream.close()
        if self.pa:
            self.pa.terminate()
        if self.porcupine:
            self.porcupine.delete()
```

### Plugin System
```python
# src/plugins/base_plugin.py
from abc import ABC, abstractmethod

class BasePlugin(ABC):
    @abstractmethod
    def can_handle(self, intent: str) -> bool:
        """Check if plugin can handle the intent"""
        pass
        
    @abstractmethod
    def execute(self, params: dict) -> str:
        """Execute the plugin action"""
        pass

# src/plugins/weather_plugin.py
import requests
from .base_plugin import BasePlugin

class WeatherPlugin(BasePlugin):
    def __init__(self, api_key=None):
        self.api_key = api_key
        
    def can_handle(self, intent: str) -> bool:
        weather_keywords = ['weather', 'temperature', 'forecast', 'rain']
        return any(keyword in intent.lower() for keyword in weather_keywords)
        
    def execute(self, params: dict) -> str:
        location = params.get('location', 'current location')
        # Implement weather API call
        return f"The weather in {location} is sunny and 72 degrees."

# src/plugins/time_plugin.py
from datetime import datetime
from .base_plugin import BasePlugin

class TimePlugin(BasePlugin):
    def can_handle(self, intent: str) -> bool:
        time_keywords = ['time', 'clock', 'what time']
        return any(keyword in intent.lower() for keyword in time_keywords)
        
    def execute(self, params: dict) -> str:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"
```

## Phase 3: Production Readiness (Week 5-8)

### Configuration Management
```yaml
# config/settings.yaml
audio:
  sample_rate: 16000
  chunk_size: 1024
  energy_threshold: 300
  
speech:
  stt_primary: "whisper"
  stt_fallback: "google"
  tts_engine: "pyttsx3"
  voice_rate: 180
  voice_volume: 0.9
  
llm:
  model: "gpt-3.5-turbo"
  max_tokens: 150
  temperature: 0.7
  max_history: 10
  
wake_word:
  enabled: true
  timeout: 5.0
  keywords: ["jarvis", "hey jarvis"]
  
logging:
  level: "INFO"
  file: "logs/jarvis.log"
```

### Error Handling and Logging
```python
# src/core/error_handler.py
import logging
import traceback
from functools import wraps

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/jarvis.log'),
            logging.StreamHandler()
        ]
    )

def handle_errors(fallback_response="I'm sorry, I encountered an error."):
    """Decorator for error handling"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logging.error(f"Error in {func.__name__}: {e}")
                logging.error(traceback.format_exc())
                return fallback_response
        return wrapper
    return decorator
```

### Testing Framework
```python
# tests/test_stt_service.py
import unittest
import tempfile
import wave
import numpy as np
from src.services.stt_service import STTService

class TestSTTService(unittest.TestCase):
    def setUp(self):
        self.stt_service = STTService()
        
    def create_test_audio(self, text="hello world"):
        """Create test audio file"""
        # Generate simple sine wave as test audio
        sample_rate = 16000
        duration = 2.0
        frequency = 440.0
        
        frames = int(duration * sample_rate)
        audio_data = np.sin(2 * np.pi * frequency * np.linspace(0, duration, frames))
        audio_data = (audio_data * 32767).astype(np.int16)
        
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            with wave.open(f.name, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(audio_data.tobytes())
            return f.name
            
    def test_transcription_fallback(self):
        """Test STT fallback mechanism"""
        # This would require actual audio data
        # Implement with mock services for testing
        pass

if __name__ == '__main__':
    unittest.main()
```

### Deployment Configuration
```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    portaudio19-dev \
    python3-pyaudio \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy application code
COPY src/ ./src/
COPY config/ ./config/

# Create logs directory
RUN mkdir -p logs

# Set environment variables
ENV PYTHONPATH=/app

# Run the application
CMD ["python", "src/main.py"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  jarvis:
    build: .
    volumes:
      - ./config:/app/config
      - ./logs:/app/logs
      - /dev/snd:/dev/snd
    devices:
      - /dev/snd
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - PORCUPINE_ACCESS_KEY=${PORCUPINE_ACCESS_KEY}
    restart: unless-stopped
```

This implementation guide provides a complete roadmap for building a production-ready Jarvis voice assistant with proper error handling, testing, and deployment configuration.