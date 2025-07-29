# Comprehensive Speech & Audio APIs Documentation Research

*Research conducted on 2025-07-27 for AAI Unified Intelligence Framework*

## Table of Contents
1. [OpenAI Whisper API (Speech-to-Text)](#openai-whisper-api)
2. [OpenAI TTS API (Text-to-Speech)](#openai-tts-api)
3. [ElevenLabs Voice API](#elevenlabs-voice-api)
4. [Azure Speech Services](#azure-speech-services)
5. [Google Speech APIs](#google-speech-apis)
6. [AssemblyAI](#assemblyai)
7. [Deepgram API](#deepgram-api)
8. [PyAudio & Python Speech Recognition](#pyaudio-speech-recognition)
9. [WebRTC VAD Implementation](#webrtc-vad)
10. [FastAPI WebSocket for Real-time Audio](#fastapi-websocket)

---

## OpenAI Whisper API (Speech-to-Text) {#openai-whisper-api}

### Official Documentation
- **Primary URL**: https://platform.openai.com/docs/guides/speech-to-text
- **Model Documentation**: https://platform.openai.com/docs/models/whisper
- **Pricing**: https://openai.com/api/pricing/

### Key Specifications
- **Model**: Whisper large-v2 available via API
- **Pricing**: $0.006 per minute of audio transcription
- **Supported Formats**: m4a, mp3, mp4, mpeg, mpga, wav, webm
- **Languages**: Multilingual support with automatic language detection
- **File Size Limit**: Up to 25 MB per request

### API Endpoints
- **Transcriptions**: `/v1/audio/transcriptions` (transcribes in source language)
- **Translations**: `/v1/audio/translations` (transcribes into English)

### Code Examples

#### Basic Python Implementation
```python
import openai

# Transcription
with open("audio.mp3", "rb") as audio_file:
    transcript = openai.Audio.transcribe("whisper-1", audio_file)
    print(transcript.text)

# Translation to English
with open("audio.mp3", "rb") as audio_file:
    translation = openai.Audio.translate("whisper-1", audio_file)
    print(translation.text)
```

#### Advanced Configuration
```python
import openai

with open("audio.mp3", "rb") as audio_file:
    transcript = openai.Audio.transcribe(
        "whisper-1",
        audio_file,
        response_format="verbose_json",
        timestamp_granularities=["word", "segment"]
    )
    print(transcript)
```

### Best Practices
- Use turbo model for English transcription
- Use multilingual models (tiny, base, small, medium, large) for translation tasks
- Optimize audio quality before uploading
- Consider chunking large files to avoid size limits

---

## OpenAI TTS API (Text-to-Speech) {#openai-tts-api}

### Official Documentation
- **Primary URL**: https://platform.openai.com/docs/guides/text-to-speech
- **Pricing**: https://openai.com/api/pricing/
- **Playground**: https://openai.fm

### 2025 Updates
- **New Model**: gpt-4o-mini-tts with enhanced steerability
- **Custom Instructions**: Ability to instruct how the voice should speak
- **11 Base Voices**: Customizable with personality instructions

### Pricing Structure
- **TTS-1**: $0.015 per 1,000 characters
- **TTS-1-HD**: $0.030 per 1,000 characters  
- **gpt-4o-mini-tts**: $0.60 per million tokens (~1.5 cents per minute)

### Available Models
1. **TTS-1**: Optimized for real-time applications
2. **TTS-1-HD**: Optimized for quality
3. **gpt-4o-mini-tts**: Advanced model with custom instructions

### Code Examples

#### Basic Text-to-Speech
```python
import openai

response = openai.audio.speech.create(
    model="tts-1",
    voice="alloy",
    input="Hello world! This is a streaming test."
)

response.stream_to_file("output.mp3")
```

#### Advanced with Custom Instructions
```python
import openai

response = openai.audio.speech.create(
    model="gpt-4o-mini-tts",
    voice="shimmer",
    input="Welcome to our customer service.",
    instructions="Talk like a sympathetic customer service agent"
)

response.stream_to_file("customer_service.mp3")
```

### Available Voices
- alloy, echo, fable, onyx, nova, shimmer (standard voices)
- 11 total base voices available with custom instructions

### Usage Requirements
- **Disclosure Required**: Must inform users that voice is AI-generated
- **Language Support**: Optimized for English, supports multiple languages
- **Output Formats**: MP3, Opus, AAC, FLAC

---

## ElevenLabs Voice API {#elevenlabs-voice-api}

### Official Documentation
- **Primary URL**: https://elevenlabs.io/docs/overview
- **API Reference**: https://elevenlabs.io/developers
- **Pricing**: https://elevenlabs.io/pricing/api
- **GitHub SDK**: https://github.com/elevenlabs/elevenlabs-python

### Available Models (2025)

#### 1. Eleven v3 (Alpha)
- **Features**: Most emotionally rich and expressive
- **Languages**: 70+ languages
- **Character Limit**: 10,000 characters
- **Special**: Natural multi-speaker dialogue
- **Status**: Public API coming soon (contact sales for early access)

#### 2. Eleven Flash v2.5
- **Features**: Fastest synthesis (~75ms latency)
- **Languages**: 32 languages
- **Character Limit**: 40,000 characters
- **Pricing**: 50% lower cost per character
- **Use Case**: Real-time applications, conversational AI

#### 3. Eleven Turbo v2.5
- **Features**: Balance of quality and speed
- **Languages**: Multiple languages
- **Character Limit**: Variable
- **Use Case**: When you need better quality than Flash but can accept higher latency

#### 4. Eleven Multilingual v2
- **Features**: Consistent quality across languages
- **Languages**: 29 languages
- **Character Limit**: 10,000 characters
- **Use Case**: High-quality multilingual applications

### Pricing Structure
- **V1 Models**: 1 credit per character
- **V2.5 Flash/Turbo**: 0.5-1 credit per character (discounted)
- **Enterprise**: Custom pricing for high-volume usage

### Code Examples

#### Python SDK Basic Usage
```python
from elevenlabs import VoiceSettings, generate, play

audio = generate(
    text="Hello! 你好! Hola! नमस्ते! Bonjour! こんにちは! مرحبا! 안녕하세요! Ciao! Cześć! Привет! வணக்கம்!",
    voice="Rachel",
    model="eleven_multilingual_v2"
)

play(audio)
```

#### Advanced Voice Configuration
```python
from elevenlabs import generate, VoiceSettings

audio = generate(
    text="This is a test of voice customization.",
    voice="Rachel",
    voice_settings=VoiceSettings(
        stability=0.71,
        similarity_boost=0.5,
        style=0.0,
        use_speaker_boost=True
    )
)
```

### Key Features
- **SOC2 & GDPR Compliance**: Enterprise security standards
- **Voice Cloning**: Custom voice creation capabilities
- **Real-time Streaming**: Low-latency audio generation
- **Grants Program**: Free usage for startups (200+ hours)

---

## Azure Speech Services {#azure-speech-services}

### Official Documentation
- **Primary URL**: https://learn.microsoft.com/en-us/azure/cognitive-services/speech-service/
- **Pricing**: https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/

### Core Capabilities
1. **Speech Recognition** (Speech-to-Text)
2. **Text-to-Speech Synthesis**
3. **Real-time Speech Translation**
4. **Conversation Transcription**
5. **Bot Experience Integration**

### Supported Languages & SDKs
- **Languages**: C#, C++, Java, JavaScript, Objective-C, Swift, Python
- **Platforms**: Azure Cloud, Kubernetes, Azure Container Instances
- **Tools**: Speech Studio, Speech CLI

### Key Features
- **Custom Speech Models**: Train models for specific domains
- **Batch Transcription**: Process large audio files
- **Pronunciation Assessment**: Evaluate speech pronunciation
- **Neural Custom Voice**: Create custom synthetic voices
- **SSML Support**: Speech Synthesis Markup Language
- **Container Deployment**: On-premises deployment options

### Code Examples

#### Speech-to-Text
```python
import azure.cognitiveservices.speech as speechsdk

# Set up speech config
speech_config = speechsdk.SpeechConfig(subscription="YourSubscriptionKey", region="YourRegion")
audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)

# Create recognizer
speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

# Recognize speech
result = speech_recognizer.recognize_once_async().get()
print(result.text)
```

#### Text-to-Speech
```python
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(subscription="YourSubscriptionKey", region="YourRegion")
audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)

synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

# Synthesize speech
result = synthesizer.speak_text_async("Hello Azure Speech Services!").get()
```

### Pricing Model
- **Pay-per-use**: Charged per transaction/hour
- **Free Tier**: Available with limitations
- **Enterprise**: Custom pricing for high-volume usage

---

## Google Speech APIs {#google-speech-apis}

### Speech-to-Text API

#### Official Documentation
- **Primary URL**: https://cloud.google.com/speech-to-text/docs
- **Pricing**: https://cloud.google.com/speech-to-text/pricing

#### Key Features
- **Recognition Types**: Sync (short audio), Async (long audio), Streaming (real-time)
- **Speaker Separation**: Diarization capabilities
- **Language Support**: 125+ languages and variants
- **Model Selection**: Latest, enhanced, and basic models

#### Code Examples
```python
from google.cloud import speech

client = speech.SpeechClient()

# Sync recognition
with open("audio.wav", "rb") as audio_file:
    content = audio_file.read()

audio = speech.RecognitionAudio(content=content)
config = speech.RecognitionConfig(
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
    sample_rate_hertz=16000,
    language_code="en-US",
)

response = client.recognize(config=config, audio=audio)
for result in response.results:
    print(f"Transcript: {result.alternatives[0].transcript}")
```

### Text-to-Speech API

#### Official Documentation
- **Primary URL**: https://cloud.google.com/text-to-speech/docs

#### Key Features
- **SSML Support**: Advanced speech synthesis markup
- **Device Profiles**: Optimize for different playback devices
- **Voice Selection**: Multiple voices per language
- **Audio Formats**: MP3, WAV, OGG

#### Code Examples
```python
from google.cloud import texttospeech

client = texttospeech.TextToSpeechClient()

synthesis_input = texttospeech.SynthesisInput(text="Hello, Google Text-to-Speech!")

voice = texttospeech.VoiceSelectionParams(
    language_code="en-US",
    ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
)

audio_config = texttospeech.AudioConfig(
    audio_encoding=texttospeech.AudioEncoding.MP3
)

response = client.synthesize_speech(
    input=synthesis_input, voice=voice, audio_config=audio_config
)

with open("output.mp3", "wb") as out:
    out.write(response.audio_content)
```

### Pricing Structure
- **Free Tier**: Monthly free usage quotas
- **Pay-per-use**: Based on audio duration/characters
- **Discount Tiers**: Volume-based pricing

---

## AssemblyAI {#assemblyai}

### Official Documentation
- **Primary URL**: https://www.assemblyai.com/docs
- **API Reference**: https://www.assemblyai.com/docs/api-reference

### Core Products

#### 1. Speech-to-Text
- **Pre-recorded**: Batch transcription of audio/video files
- **Streaming**: Real-time audio transcription
- **Features**: Speaker diarization, sentiment analysis, auto-punctuation

#### 2. LeMUR (Large Language Models for Speech)
- **Audio Intelligence**: Apply LLMs to spoken content
- **Summarization**: Automatic content summarization
- **Question Answering**: Query audio content

#### 3. Audio Intelligence
- **Use Cases**: Business workflows, personal productivity
- **Advanced Analysis**: Topic detection, content categorization

### Code Examples

#### Basic Transcription
```python
import assemblyai as aai

aai.settings.api_key = "YOUR_API_KEY"

transcriber = aai.Transcriber()
transcript = transcriber.transcribe("https://assembly.ai/wildfires.mp3")

print(transcript.text)
```

#### Real-time Streaming
```python
import assemblyai as aai

def on_open(session_opened: aai.RealtimeSessionOpened):
    print("Session opened")

def on_data(transcript: aai.RealtimeTranscript):
    if not transcript.partial:
        print(transcript.text)

def on_error(error: aai.RealtimeError):
    print("Error:", error)

transcriber = aai.RealtimeTranscriber(
    sample_rate=16000,
    on_data=on_data,
    on_error=on_error,
    on_open=on_open,
)

transcriber.connect()
transcriber.stream(audio_data)
transcriber.close()
```

### Key Features
- **Developer-first API**: Simple integration
- **Industry-leading Models**: High accuracy transcription
- **Comprehensive Documentation**: Detailed guides and examples
- **Community Support**: Discord community and status page

---

## Deepgram API {#deepgram-api}

### Official Documentation
- **Primary URL**: https://developers.deepgram.com/docs
- **API Reference**: https://developers.deepgram.com/reference

### Core Capabilities
1. **Voice Agent**: Conversational AI capabilities
2. **Speech-to-Text**: Pre-recorded and live streaming
3. **Text-to-Speech**: Voice synthesis
4. **Audio Intelligence**: Advanced audio analysis

### Transcription Modes
- **Pre-recorded**: Batch audio file transcription
- **Live Streaming**: Real-time WebSocket-based transcription
- **WebSocket Communication**: Bidirectional audio streaming

### SDK Support
- **Python**: Official Python SDK
- **JavaScript**: Node.js and browser support
- **Go**: Go language SDK
- **NET**: C# and .NET support

### Code Examples

#### Pre-recorded Transcription (Python)
```python
from deepgram import DeepgramClient, PrerecordedOptions

deepgram = DeepgramClient("YOUR_API_KEY")

with open("audio.wav", "rb") as file:
    buffer_data = file.read()

options = PrerecordedOptions(
    model="nova-2",
    smart_format=True,
)

response = deepgram.listen.prerecorded.v("1").transcribe_file(
    {"buffer": buffer_data}, options
)

print(response.results.channels[0].alternatives[0].transcript)
```

#### Live Streaming
```python
from deepgram import DeepgramClient, LiveTranscriptionEvents, LiveOptions

deepgram = DeepgramClient("YOUR_API_KEY")

def on_message(self, result, **kwargs):
    sentence = result.channel.alternatives[0].transcript
    if len(sentence) == 0:
        return
    print(f"speaker: {sentence}")

dg_connection = deepgram.listen.live.v("1")
dg_connection.on(LiveTranscriptionEvents.Transcript, on_message)

options = LiveOptions(
    model="nova-2",
    punctuate=True,
    language="en-US",
    encoding="linear16",
    channels=1,
    sample_rate=16000,
)

dg_connection.start(options)
# Send audio data to dg_connection
dg_connection.finish()
```

### Key Features
- **Ultra-low Latency**: ~75ms response time
- **High Accuracy**: Industry-leading transcription accuracy
- **Multiple Languages**: Support for numerous languages
- **Developer Tools**: Playground, forums, community support

---

## PyAudio & Python Speech Recognition {#pyaudio-speech-recognition}

### PyAudio Documentation
- **PyPI**: https://pypi.org/project/PyAudio/
- **Requirements**: PyAudio 0.2.11+ required for microphone input

### SpeechRecognition Library
- **PyPI**: https://pypi.org/project/SpeechRecognition/
- **GitHub**: https://github.com/Uberi/speech_recognition

### Installation
```bash
# Install SpeechRecognition
pip install SpeechRecognition

# Install PyAudio (required for microphone input)
pip install PyAudio

# On Ubuntu/Debian
sudo apt install python3-pyaudio
```

### Core Classes

#### 1. Recognizer Class
- **Purpose**: Main speech recognition functionality
- **Methods**: 7 recognition methods for different APIs
- **Configuration**: Energy threshold, timeout settings

#### 2. Microphone Class
- **Purpose**: Capture audio from microphone
- **Requirements**: PyAudio dependency
- **Configuration**: Device selection, sample rate

### Code Examples

#### Basic Microphone Recognition
```python
import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something!")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio)
    print(f"You said: {text}")
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError as e:
    print(f"Error: {e}")
```

#### Advanced Configuration
```python
import speech_recognition as sr

r = sr.Recognizer()

# Adjust for ambient noise
with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=1)
    
# Set energy threshold
r.energy_threshold = 300

# Recognition with timeout
with sr.Microphone() as source:
    audio = r.listen(source, timeout=5, phrase_time_limit=10)

# Multiple recognition engines
try:
    # Google Speech Recognition
    google_result = r.recognize_google(audio)
    
    # Google Cloud Speech
    cloud_result = r.recognize_google_cloud(audio)
    
    # Offline with CMU Sphinx
    sphinx_result = r.recognize_sphinx(audio)
    
except sr.UnknownValueError:
    print("Speech not understood")
```

#### File-based Recognition
```python
import speech_recognition as sr

r = sr.Recognizer()

with sr.AudioFile("audio.wav") as source:
    audio = r.record(source)
    
text = r.recognize_google(audio)
print(text)
```

### Supported APIs
1. **Google Speech Recognition** (default, free)
2. **Google Cloud Speech** (requires google-cloud-speech)
3. **CMU Sphinx** (offline, requires pocketsphinx)
4. **Microsoft Bing Voice Recognition**
5. **IBM Speech to Text**
6. **Whisper** (OpenAI)
7. **Wit.ai**

### Best Practices
- **Energy Threshold**: Recommended value of 300
- **Ambient Noise**: Use `adjust_for_ambient_noise()` with 0.5-1 second duration
- **Timeout Settings**: Set appropriate timeout and phrase limits
- **Error Handling**: Handle `UnknownValueError` and `RequestError`

### Common Issues & Solutions
1. **Microphone Not Working**: Check PyAudio installation and device permissions
2. **High Energy Threshold**: Use `adjust_for_ambient_noise()` before recognition
3. **Memory Issues**: Use PyAudio 0.2.11+ to avoid known bugs

---

## WebRTC VAD Implementation {#webrtc-vad}

### Official Documentation
- **GitHub**: https://github.com/wiseman/py-webrtcvad
- **PyPI**: https://pypi.org/project/webrtcvad/
- **Alternative**: https://pypi.org/project/webrtcvad-wheels/

### Installation
```bash
pip install webrtcvad
# or newer fork
pip install webrtcvad-wheels
```

### Core Functionality
Voice Activity Detection (VAD) classifies audio data as voiced or unvoiced using WebRTC's algorithm.

### Audio Requirements
- **Format**: 16-bit mono PCM only
- **Sample Rates**: 8000, 16000, 32000, or 48000 Hz
- **Frame Duration**: 10, 20, or 30 ms

### Code Examples

#### Basic VAD Usage
```python
import webrtcvad
import wave
import sys

# Initialize VAD
vad = webrtcvad.Vad()

# Set aggressiveness (0-3, 3 most aggressive)
vad.set_mode(1)

# Open audio file
wf = wave.open("audio.wav", 'rb')
sample_rate = wf.getframerate()
frame_duration = 30  # ms
frame_size = int(sample_rate * frame_duration / 1000) * 2  # 2 bytes per sample

# Process frames
frames = []
while True:
    frame = wf.readframes(frame_size // 2)  # readframes takes samples, not bytes
    if len(frame) == 0:
        break
    
    is_speech = vad.is_speech(frame, sample_rate)
    if is_speech:
        frames.append(frame)

wf.close()
```

#### Real-time VAD with PyAudio
```python
import webrtcvad
import pyaudio
import sys

# Audio configuration
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = int(RATE * 0.03)  # 30ms frames

# Initialize
vad = webrtcvad.Vad(2)  # Aggressiveness level 2
audio = pyaudio.PyAudio()

# Open stream
stream = audio.open(format=FORMAT,
                   channels=CHANNELS,
                   rate=RATE,
                   input=True,
                   frames_per_buffer=CHUNK)

print("Listening... Press Ctrl+C to stop")

try:
    while True:
        frame = stream.read(CHUNK)
        is_speech = vad.is_speech(frame, RATE)
        
        if is_speech:
            print("Speech detected!")
        else:
            print("Silence")
            
except KeyboardInterrupt:
    print("Stopping...")

# Cleanup
stream.stop_stream()
stream.close()
audio.terminate()
```

#### Advanced VAD with Buffering
```python
import webrtcvad
import collections
import sys

class VADProcessor:
    def __init__(self, aggressiveness=2, sample_rate=16000, frame_duration=30):
        self.vad = webrtcvad.Vad(aggressiveness)
        self.sample_rate = sample_rate
        self.frame_duration = frame_duration
        self.frame_size = int(sample_rate * frame_duration / 1000) * 2
        
        # Buffering for smoother detection
        self.ring_buffer = collections.deque(maxlen=10)
        self.triggered = False
        
    def process_frame(self, frame):
        """Process a single audio frame and return speech detection result."""
        is_speech = self.vad.is_speech(frame, self.sample_rate)
        
        self.ring_buffer.append((frame, is_speech))
        
        if not self.triggered:
            # Look for speech start
            num_voiced = len([f for f, speech in self.ring_buffer if speech])
            if num_voiced > 0.7 * self.ring_buffer.maxlen:
                self.triggered = True
                return 'speech_start'
        else:
            # Look for speech end
            num_unvoiced = len([f for f, speech in self.ring_buffer if not speech])
            if num_unvoiced > 0.8 * self.ring_buffer.maxlen:
                self.triggered = False
                return 'speech_end'
                
        return 'speech' if is_speech else 'silence'
```

### Aggressiveness Levels
- **0**: Least aggressive (more permissive)
- **1**: Low aggressiveness
- **2**: Medium aggressiveness
- **3**: Most aggressive (strict filtering)

### Limitations
- **Simple Model**: Not suitable for complex audio environments
- **False Positives**: May trigger on music, birdsong, or similar sounds
- **Real-time Oriented**: Optimized for speed over accuracy

### Alternative VAD Solutions
1. **SileroVAD**: More accurate, MIT license
2. **Picovoice Cobra**: Commercial solution with better performance
3. **Deep Learning Models**: Custom trained models for specific use cases

---

## FastAPI WebSocket for Real-time Audio {#fastapi-websocket}

### Official Documentation
- **Primary URL**: https://fastapi.tiangolo.com/advanced/websockets/
- **WebSocket Guide**: https://fastapi.tiangolo.com/advanced/websockets/

### Installation
```bash
pip install fastapi websockets uvicorn
```

### Basic WebSocket Setup

#### Server Implementation
```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import json

app = FastAPI()

# Store active connections
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"You wrote: {data}", websocket)
            await manager.broadcast(f"Client #{client_id} says: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"Client #{client_id} left the chat")
```

### Audio Streaming Implementation

#### Real-time Audio Processing
```python
from fastapi import FastAPI, WebSocket
import asyncio
import base64
import json
import speech_recognition as sr
import io
import wave

app = FastAPI()

@app.websocket("/audio")
async def audio_websocket(websocket: WebSocket):
    await websocket.accept()
    
    recognizer = sr.Recognizer()
    
    try:
        while True:
            # Receive audio data
            data = await websocket.receive_text()
            audio_data = json.loads(data)
            
            # Decode base64 audio
            audio_bytes = base64.b64decode(audio_data['audio'])
            
            # Process audio with speech recognition
            try:
                # Convert to AudioData format
                audio_file = io.BytesIO(audio_bytes)
                with sr.AudioFile(audio_file) as source:
                    audio = recognizer.record(source)
                
                # Recognize speech
                text = recognizer.recognize_google(audio)
                
                # Send response
                response = {
                    "type": "transcription",
                    "text": text,
                    "timestamp": audio_data.get('timestamp')
                }
                await websocket.send_text(json.dumps(response))
                
            except sr.UnknownValueError:
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Could not understand audio"
                }))
            except sr.RequestError as e:
                await websocket.send_text(json.dumps({
                    "type": "error", 
                    "message": f"Recognition service error: {e}"
                }))
                
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()
```

#### Real-time Audio with VAD
```python
from fastapi import FastAPI, WebSocket
import webrtcvad
import base64
import json
import asyncio

app = FastAPI()

class AudioProcessor:
    def __init__(self):
        self.vad = webrtcvad.Vad(2)
        self.sample_rate = 16000
        self.frame_duration = 30
        self.audio_buffer = []
        self.is_speaking = False
        
    def process_audio(self, audio_chunk):
        """Process audio chunk and return VAD result."""
        # Ensure frame is correct size
        frame_size = int(self.sample_rate * self.frame_duration / 1000) * 2
        
        if len(audio_chunk) == frame_size:
            is_speech = self.vad.is_speech(audio_chunk, self.sample_rate)
            
            if is_speech and not self.is_speaking:
                self.is_speaking = True
                return "speech_start"
            elif not is_speech and self.is_speaking:
                self.is_speaking = False
                return "speech_end"
            elif is_speech:
                return "speech_continue"
            else:
                return "silence"
        
        return "invalid_frame"

@app.websocket("/audio-vad")
async def audio_vad_websocket(websocket: WebSocket):
    await websocket.accept()
    processor = AudioProcessor()
    
    try:
        while True:
            # Receive audio data
            data = await websocket.receive_bytes()
            
            # Process with VAD
            vad_result = processor.process_audio(data)
            
            # Send VAD result
            response = {
                "type": "vad",
                "result": vad_result,
                "is_speaking": processor.is_speaking
            }
            await websocket.send_text(json.dumps(response))
            
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()
```

### Client-side JavaScript Implementation

#### Basic Audio Recording
```javascript
class AudioStreamer {
    constructor(wsUrl) {
        this.ws = new WebSocket(wsUrl);
        this.mediaRecorder = null;
        this.audioContext = null;
        
        this.ws.onopen = () => console.log('WebSocket connected');
        this.ws.onmessage = (event) => this.handleMessage(event);
        this.ws.onclose = () => console.log('WebSocket disconnected');
    }
    
    async startRecording() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ 
                audio: {
                    sampleRate: 16000,
                    channelCount: 1,
                    echoCancellation: true,
                    noiseSuppression: true
                } 
            });
            
            this.mediaRecorder = new MediaRecorder(stream, {
                mimeType: 'audio/webm'
            });
            
            this.mediaRecorder.ondataavailable = (event) => {
                if (event.data.size > 0) {
                    this.sendAudioData(event.data);
                }
            };
            
            // Send data every 100ms
            this.mediaRecorder.start(100);
            
        } catch (error) {
            console.error('Error starting recording:', error);
        }
    }
    
    stopRecording() {
        if (this.mediaRecorder) {
            this.mediaRecorder.stop();
        }
    }
    
    sendAudioData(audioBlob) {
        const reader = new FileReader();
        reader.onload = () => {
            const base64Audio = btoa(reader.result);
            const message = {
                audio: base64Audio,
                timestamp: Date.now()
            };
            this.ws.send(JSON.stringify(message));
        };
        reader.readAsBinaryString(audioBlob);
    }
    
    handleMessage(event) {
        const data = JSON.parse(event.data);
        console.log('Received:', data);
        
        if (data.type === 'transcription') {
            document.getElementById('transcription').textContent = data.text;
        } else if (data.type === 'vad') {
            document.getElementById('vad-status').textContent = data.result;
        }
    }
}

// Usage
const streamer = new AudioStreamer('ws://localhost:8000/audio');
```

### Advanced Features

#### Authentication with Dependencies
```python
from fastapi import FastAPI, WebSocket, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()
security = HTTPBearer()

async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # Implement token verification logic
    if credentials.credentials != "valid_token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    return credentials.credentials

@app.websocket("/secure-audio")
async def secure_audio_websocket(
    websocket: WebSocket,
    token: str = Depends(verify_token)
):
    await websocket.accept()
    # Secure audio processing...
```

#### Rate Limiting and Quality Control
```python
import time
from collections import defaultdict

class RateLimiter:
    def __init__(self, max_requests=100, window=60):
        self.max_requests = max_requests
        self.window = window
        self.requests = defaultdict(list)
    
    def is_allowed(self, client_id):
        now = time.time()
        client_requests = self.requests[client_id]
        
        # Remove old requests
        self.requests[client_id] = [
            req_time for req_time in client_requests 
            if now - req_time < self.window
        ]
        
        # Check if under limit
        if len(self.requests[client_id]) < self.max_requests:
            self.requests[client_id].append(now)
            return True
        
        return False

rate_limiter = RateLimiter()

@app.websocket("/rate-limited-audio/{client_id}")
async def rate_limited_websocket(websocket: WebSocket, client_id: str):
    await websocket.accept()
    
    try:
        while True:
            if not rate_limiter.is_allowed(client_id):
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "Rate limit exceeded"
                }))
                continue
                
            # Process audio normally
            data = await websocket.receive_text()
            # ... audio processing logic
            
    except Exception as e:
        print(f"WebSocket error: {e}")
```

### Production Considerations

#### Scalability
- Use Redis for broadcasting across multiple server instances
- Implement connection pooling and load balancing
- Consider using ASGI servers like Uvicorn with multiple workers

#### Security
- Implement proper authentication and authorization
- Use HTTPS/WSS in production
- Validate and sanitize all incoming data
- Implement rate limiting and DDoS protection

#### Performance
- Use binary WebSocket messages for audio data
- Implement audio compression for bandwidth efficiency
- Use chunked processing for large audio streams
- Monitor memory usage and implement cleanup mechanisms

---

## Summary & Implementation Guidelines

### API Selection Criteria

#### For Real-time Applications
1. **Deepgram**: Ultra-low latency (~75ms), excellent for live transcription
2. **AssemblyAI**: Strong real-time features with advanced audio intelligence
3. **ElevenLabs Flash v2.5**: Fastest TTS synthesis (~75ms)
4. **OpenAI gpt-4o-mini-tts**: Good balance of speed and customization

#### For High-Quality Batch Processing
1. **OpenAI Whisper**: Excellent accuracy, multilingual support
2. **Google Speech APIs**: Comprehensive language support, enterprise features
3. **Azure Speech Services**: Full-featured with custom model training
4. **ElevenLabs v3**: Most expressive voice synthesis (when available)

#### For Cost-Effectiveness
1. **OpenAI Whisper**: $0.006/minute for STT
2. **OpenAI TTS-1**: $0.015/1000 characters
3. **Google APIs**: Generous free tiers
4. **PyAudio + SpeechRecognition**: Free offline options

### Best Practices for Implementation

#### 1. Audio Quality Optimization
- Use 16kHz sample rate for speech recognition
- Implement noise reduction and echo cancellation
- Use appropriate audio formats (WAV for quality, MP3 for size)

#### 2. Real-time Processing
- Implement WebRTC VAD for efficient audio segmentation
- Use WebSocket connections for low-latency streaming
- Buffer audio appropriately to avoid dropouts

#### 3. Error Handling
- Implement comprehensive error handling for all API calls
- Use fallback recognition services for redundancy
- Handle network issues gracefully with retry mechanisms

#### 4. Security & Privacy
- Encrypt audio data in transit and at rest
- Implement proper authentication for all endpoints
- Comply with data privacy regulations (GDPR, CCPA)
- Consider on-premises solutions for sensitive data

#### 5. Performance Monitoring
- Track API response times and accuracy metrics
- Monitor audio quality and connection stability
- Implement logging for debugging and optimization

This comprehensive documentation provides the foundation for implementing robust speech and audio processing systems using the latest APIs and technologies available in 2025.