"""
NexVoice AI OS - Configuration Manager
"""

import os
import json
from pathlib import Path

class Config:
    """Central configuration management"""

    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent.absolute()
    DATA_DIR = PROJECT_ROOT / "data"
    MODELS_DIR = PROJECT_ROOT / "models"

    # Voice Settings
    VOICE_ENABLED = True
    WAKE_WORD = "hey nexvoice"
    LANGUAGE = "en-US"
    SAMPLE_RATE = 16000

    # Vosk Model Settings
    VOSK_MODEL_PATH = str(MODELS_DIR / "vosk-model-en-us-0.22")

    # TTS Settings
    TTS_ENGINE = "pyttsx3"  # pyttsx3, espeak, gtts
    TTS_VOICE_ID = None
    TTS_RATE = 150
    TTS_VOLUME = 0.9

    # Memory Settings
    MEMORY_DB_PATH = str(DATA_DIR / "memory.db")
    MAX_SHORT_TERM_MEMORY = 50

    # Knowledge Settings
    KNOWLEDGE_DB_PATH = str(DATA_DIR / "knowledge.db")
    WIKI_DUMP_PATH = str(DATA_DIR / "wiki")
    MAX_SEARCH_RESULTS = 5

    # Tool Settings
    TOOLS_ENABLED = ["calculator", "alarm", "file_manager", "notes", "system"]

    # Web Interface
    WEB_TITLE = "NexVoice AI OS"
    WEB_THEME = "dark"

    def __init__(self):
        self.load_custom_config()

    def load_custom_config(self):
        """Load user custom configuration"""
        config_file = self.PROJECT_ROOT / "config" / "user_config.json"
        if config_file.exists():
            with open(config_file, 'r') as f:
                custom = json.load(f)
                for key, value in custom.items():
                    if hasattr(self, key):
                        setattr(self, key, value)

    def save_config(self):
        """Save current configuration"""
        config_file = self.PROJECT_ROOT / "config" / "user_config.json"
        config_data = {
            "VOICE_ENABLED": self.VOICE_ENABLED,
            "WAKE_WORD": self.WAKE_WORD,
            "LANGUAGE": self.LANGUAGE,
            "TTS_ENGINE": self.TTS_ENGINE,
            "TTS_RATE": self.TTS_RATE,
            "TOOLS_ENABLED": self.TOOLS_ENABLED,
            "WEB_THEME": self.WEB_THEME
        }
        with open(config_file, 'w') as f:
            json.dump(config_data, f, indent=2)

    def status(self):
        return f"Loaded ({self.LANGUAGE})"
