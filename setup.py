#!/usr/bin/env python3
"""
NexVoice AI OS - Setup Script
Downloads models and initializes the system
"""

import os
import sys
import urllib.request
import zipfile
from pathlib import Path

MODELS_DIR = Path("models")
MODELS_DIR.mkdir(exist_ok=True)

VOSK_MODELS = {
    "en-us": {
        "url": "https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip",
        "size": "1.8GB",
        "folder": "vosk-model-en-us-0.22"
    },
    "en-us-small": {
        "url": "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip",
        "size": "40MB",
        "folder": "vosk-model-small-en-us-0.15"
    }
}

def download_file(url, destination):
    """Download file with progress"""
    print(f"Downloading from {url}...")
    print(f"This may take a while depending on your connection.")

    def report_progress(block_num, block_size, total_size):
        downloaded = block_num * block_size
        percent = min(downloaded * 100 / total_size, 100)
        print(f"\rProgress: {percent:.1f}%", end="", flush=True)

    urllib.request.urlretrieve(url, destination, reporthook=report_progress)
    print("\nDownload complete!")

def extract_zip(zip_path, extract_to):
    """Extract zip file"""
    print(f"Extracting {zip_path}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print("Extraction complete!")

def setup_vosk_model(model_key="en-us-small"):
    """Download and setup Vosk model"""
    model_info = VOSK_MODELS.get(model_key)
    if not model_info:
        print(f"Unknown model: {model_key}")
        return False

    model_path = MODELS_DIR / model_info["folder"]

    if model_path.exists():
        print(f"Model already exists at {model_path}")
        return True

    zip_path = MODELS_DIR / f"{model_info['folder']}.zip"

    try:
        download_file(model_info["url"], zip_path)
        extract_zip(zip_path, MODELS_DIR)
        os.remove(zip_path)
        print(f"✅ Vosk model ready at {model_path}")
        return True
    except Exception as e:
        print(f"❌ Error setting up model: {e}")
        return False

def init_directories():
    """Create necessary directories"""
    dirs = ["data", "models", "config", "logs"]
    for d in dirs:
        Path(d).mkdir(exist_ok=True)
    print("✅ Directories initialized")

def main():
    print("="*60)
    print("   NEXVOICE AI OS - Setup")
    print("="*60)

    init_directories()

    print("\n1. Installing dependencies...")
    os.system(f"{sys.executable} -m pip install -r requirements.txt")

    print("\n2. Downloading Vosk speech model...")
    print("   Choose model:")
    print("   1. Small model (40MB) - Faster, less accurate")
    print("   2. Full model (1.8GB) - Slower, more accurate")

    choice = input("\nEnter choice (1/2) [default: 1]: ").strip() or "1"
    model_key = "en-us-small" if choice == "1" else "en-us"

    setup_vosk_model(model_key)

    print("\n3. Initializing databases...")
    from core.memory import NexMemory
    from core.search import KnowledgeSearch

    memory = NexMemory()
    search = KnowledgeSearch()

    # Add some default knowledge
    default_knowledge = [
        ("NexVoice", "NexVoice is an offline AI operating system that provides voice-controlled assistance without internet.", "system"),
        ("Python", "Python is a high-level programming language known for its simplicity and readability.", "technology"),
        ("AI", "Artificial Intelligence is the simulation of human intelligence by machines.", "technology"),
    ]

    for title, content, category in default_knowledge:
        search.add_article(title, content, category)

    print("✅ Default knowledge loaded")

    print("\n" + "="*60)
    print("   Setup Complete!")
    print("="*60)
    print("\nRun the system with:")
    print("   python app.py --mode cli     (Command line)")
    print("   python app.py --mode web     (Web interface)")
    print("   python app.py --mode voice   (Voice only)")

if __name__ == "__main__":
    main()
