"""
NexVoice AI OS - Voice Engine
Offline Speech-to-Text and Text-to-Speech
"""

import os
import sys
import json
import queue
import threading
import subprocess
from pathlib import Path
from typing import Callable, Optional

class NexVoice:
    """
    Offline Voice Processing Engine
    Uses Vosk for STT and pyttsx3 for TTS
    """

    def __init__(self, config):
        self.config = config
        self.listening = False
        self.audio_queue = queue.Queue()
        self.stt_engine = None
        self.tts_engine = None
        self.wake_word_detected = False
        self._init_engines()

    def _init_engines(self):
        """Initialize STT and TTS engines"""
        try:
            self._init_stt()
            self._init_tts()
            print("🎤 Voice engines initialized successfully")
        except Exception as e:
            print(f"⚠️  Voice initialization warning: {e}")
            print("   Falling back to text-only mode")

    def _init_stt(self):
        """Initialize Speech-to-Text engine (Vosk)"""
        try:
            from vosk import Model, KaldiRecognizer

            model_path = self.config.VOSK_MODEL_PATH

            # Check if model exists
            if not os.path.exists(model_path):
                print(f"⚠️  Vosk model not found at {model_path}")
                print("   Please download a model from https://alphacephei.com/vosk/models")
                print("   Or run: python setup.py --download-models")
                return

            self.stt_model = Model(model_path)
            self.stt_recognizer = KaldiRecognizer(self.stt_model, self.config.SAMPLE_RATE)
            self.stt_available = True

        except ImportError:
            print("⚠️  Vosk not installed. Run: pip install vosk")
            self.stt_available = False

    def _init_tts(self):
        """Initialize Text-to-Speech engine"""
        try:
            import pyttsx3
            self.tts_engine = pyttsx3.init()

            # Configure voice properties
            self.tts_engine.setProperty('rate', self.config.TTS_RATE)
            self.tts_engine.setProperty('volume', self.config.TTS_VOLUME)

            # Set voice if specified
            if self.config.TTS_VOICE_ID:
                self.tts_engine.setProperty('voice', self.config.TTS_VOICE_ID)

            self.tts_available = True

        except ImportError:
            print("⚠️  pyttsx3 not installed. Run: pip install pyttsx3")
            self.tts_available = False

    def start_listening(self, callback: Callable[[str], None]):
        """Start continuous listening with wake word detection"""
        if not self.stt_available:
            print("❌ STT not available. Cannot start voice mode.")
            return

        self.listening = True
        self.callback = callback

        try:
            import pyaudio

            self.audio = pyaudio.PyAudio()
            self.stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self.config.SAMPLE_RATE,
                input=True,
                frames_per_buffer=8192
            )
            self.stream.start_stream()

            print("🎙️  Listening... (Say 'Hey NexVoice' to activate)")

            while self.listening:
                try:
                    data = self.stream.read(4096, exception_on_overflow=False)

                    if self.stt_recognizer.AcceptWaveform(data):
                        result = json.loads(self.stt_recognizer.Result())
                        text = result.get("text", "").lower().strip()

                        if text:
                            print(f"🎤 Heard: {text}")

                            # Check for wake word
                            if self.config.WAKE_WORD in text:
                                self.wake_word_detected = True
                                self.speak("Yes? I'm listening.")
                                continue

                            # Process command if wake word was detected
                            if self.wake_word_detected:
                                self.callback(text)
                                self.wake_word_detected = False  # Reset after command

                except Exception as e:
                    if self.listening:
                        print(f"Audio error: {e}")

        except ImportError:
            print("❌ PyAudio not installed. Run: pip install pyaudio")
        except Exception as e:
            print(f"❌ Voice listening error: {e}")

    def stop_listening(self):
        """Stop listening"""
        self.listening = False
        if hasattr(self, 'stream'):
            self.stream.stop_stream()
            self.stream.close()
        if hasattr(self, 'audio'):
            self.audio.terminate()

    def listen_once(self) -> Optional[str]:
        """Listen for a single utterance"""
        if not self.stt_available:
            return None

        try:
            import pyaudio

            audio = pyaudio.PyAudio()
            stream = audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self.config.SAMPLE_RATE,
                input=True,
                frames_per_buffer=8192
            )
            stream.start_stream()

            print("🎙️  Listening...")

            while True:
                data = stream.read(4096, exception_on_overflow=False)
                if self.stt_recognizer.AcceptWaveform(data):
                    result = json.loads(self.stt_recognizer.Result())
                    text = result.get("text", "").strip()
                    if text:
                        stream.stop_stream()
                        stream.close()
                        audio.terminate()
                        return text

        except Exception as e:
            print(f"Listen error: {e}")
            return None

    def speak(self, text: str):
        """Text-to-Speech output"""
        if not self.tts_available:
            print(f"🤖 [TTS unavailable] {text}")
            return

        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"TTS error: {e}")
            print(f"🤖 {text}")

    def text_to_speech_file(self, text: str, filename: str):
        """Save TTS to audio file"""
        if not self.tts_available:
            return

        try:
            self.tts_engine.save_to_file(text, filename)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"TTS file error: {e}")

    def status(self):
        stt_status = "✅ Ready" if getattr(self, 'stt_available', False) else "❌ Unavailable"
        tts_status = "✅ Ready" if getattr(self, 'tts_available', False) else "❌ Unavailable"
        return f"STT: {stt_status} | TTS: {tts_status}"

    def shutdown(self):
        """Cleanup voice resources"""
        self.stop_listening()
        if self.tts_engine:
            self.tts_engine.stop()
