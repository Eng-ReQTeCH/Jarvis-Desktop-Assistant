# speech_handler.py
import pyttsx3
import pyaudio
import vosk
import json
import wave
import threading
import time

class SpeechHandler:
    def __init__(self):
        """Initialize TTS and prepare STT components"""
        # Initialize text-to-speech
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)  # Speed of speech
        self.tts_engine.setProperty('volume', 0.9)  # Volume level
        
        # STT components - will be initialized later
        self.model = r"models\vosk-model-small-en-us-0.15"
        self.recognizer = None
        self.sample_rate = 16000
        self.chunk_size = 4096
        
        print("SpeechHandler initialized")

    def speak(self, text: str) -> None:
        """Convert text to speech"""
        print(f"Assistant: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

    def initialize_stt(self, model_path: str) -> bool:
        """Initialize Vosk speech-to-text model"""
        try:
            print(f"Loading Vosk model from: {model_path}")
            self.model = vosk.Model(model_path)
            self.recognizer = vosk.KaldiRecognizer(self.model, self.sample_rate)
            print("Vosk model loaded successfully!")
            return True
        except Exception as e:
            print(f"Error loading Vosk model: {e}")
            return False

    def listen(self) -> str:
        """Listen for speech and return transcribed text"""
        if not self.recognizer:
            return "STT not initialized. Run initialize_stt() first."
        
        p = pyaudio.PyAudio()
        
        try:
            # Open audio stream
            stream = p.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            
            print("Listening... (speak now)")
            stream.start_stream()
            
            # Listen for speech (timeout after 5 seconds of silence)
            start_time = time.time()
            silence_threshold = 2.0  # seconds of silence to stop
            
            while True:
                if time.time() - start_time > 5:  # 5 second total timeout
                    break
                    
                data = stream.read(self.chunk_size, exception_on_overflow=False)
                
                if self.recognizer.AcceptWaveform(data):
                    # Final result received
                    result = json.loads(self.recognizer.Result())
                    text = result.get('text', '').strip()
                    if text:
                        print(f"Heard: {text}")
                        return text
                
                # Check for silence (simple energy-based detection)
                silence_duration = time.time() - start_time
                if silence_duration > silence_threshold:
                    break
            
            # Check for partial result
            final_result = json.loads(self.recognizer.FinalResult())
            text = final_result.get('text', '').strip()
            
            stream.stop_stream()
            stream.close()
            p.terminate()
            
            if text:
                print(f"Heard: {text}")
                return text
            else:
                print("No speech detected")
                return ""
                
        except Exception as e:
            print(f"Error in listen(): {e}")
            try:
                stream.stop_stream()
                stream.close()
                p.terminate()
            except:
                pass
            return "Sorry, I didn't catch that."

    def test_tts(self):
        """Test TTS functionality"""
        self.speak("Text to speech is working correctly.")

    def test_stt(self, model_path: str) -> bool:
        """Test full STT functionality"""
        if self.initialize_stt(model_path):
            self.speak("Say test one two three now")
            result = self.listen()
            self.speak(f"You said: {result}")
            return True
        return False

# Test the class
if __name__ == "__main__":
    handler = SpeechHandler()
    handler.test_tts()
    
    # Test STT - update path to your model
    MODEL_PATH = r"models\vosk-model-small-en-us-0.15"
    success = handler.test_stt(MODEL_PATH)
    print(f"STT test {'passed' if success else 'failed'}")
