# 🚀 NexVoice AI OS

> **Offline Voice AI Operating System**  
> "Internet-independent knowledge, voice, work & learning"

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Vosk](https://img.shields.io/badge/STT-Vosk-orange)](https://alphacephei.com/vosk/)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey)]()

---

## 🎯 What is NexVoice?

NexVoice is a **fully offline** voice-controlled AI operating system that works **without internet**. It combines:

- 🎤 **Offline Speech Recognition** (Vosk)
- 🗣️ **Offline Text-to-Speech** (pyttsx3)
- 🧠 **Rule-Based AI Brain** (No heavy ML models needed)
- 💾 **Persistent Memory System** (SQLite)
- 🔍 **Offline Knowledge Search**
- 🛠️ **Built-in Tools** (Calculator, Notes, File Manager, Alarm)
- 🌐 **Web Interface** (ChatGPT-style UI)

## ✨ Features

| Feature | Description | Status |
|---------|-------------|--------|
| 🎤 Voice Input | Offline STT with wake word detection | ✅ |
| 🗣️ Voice Output | Offline TTS with natural speech | ✅ |
| 🧠 AI Brain | Rule-based intelligence engine | ✅ |
| 💾 Memory | Short-term + Long-term + Personality | ✅ |
| 🔍 Search | Fuzzy knowledge search | ✅ |
| 🧮 Calculator | Safe math expression evaluator | ✅ |
| 📝 Notes | Voice note taking | ✅ |
| 📁 File Manager | Directory listing & management | ✅ |
| ⏰ Alarm | Set reminders | ✅ |
| 🌐 Web UI | ChatGPT-style interface | ✅ |
| 📱 Android | APK support (planned) | 🔄 |
| 🖥️ Desktop | Native desktop app (planned) | 🔄 |

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/yourusername/NexVoiceOS.git
cd NexVoiceOS
python setup.py
```

### 2. Run the System

```bash
# Command Line Mode
python app.py --mode cli

# Web Interface Mode
python app.py --mode web --port 8080

# Full Voice Mode
python app.py --mode voice
```

### 3. Interact

**CLI Mode:**
```
You > What time is it?
NexVoice > The current time is 03:45 PM.

You > Calculate 15 * 23
NexVoice > The result of 15 * 23 is 345

You > Tell me a joke
NexVoice > Why don't scientists trust atoms? Because they make up everything!
```

**Voice Mode:**
Say: `"Hey NexVoice, what is Python?"`

## 🏗️ Architecture

```
Voice Input
    ↓
Speech Engine (Vosk - Offline STT)
    ↓
Intent Detector (Pattern Matching)
    ↓
Knowledge Engine (SQLite + Rules)
    ↓
Action Engine (Tools / Commands)
    ↓
Memory System (SQLite + Long-term)
    ↓
Voice Output (pyttsx3 - Offline TTS)
```

## 📁 Project Structure

```
NexVoiceOS/
├── app.py                 # Main entry point
├── setup.py              # Setup & model download
├── requirements.txt      # Dependencies
│
├── core/
│   ├── brain.py          # AI brain engine
│   ├── voice.py          # STT/TTS engine
│   ├── memory.py         # 3-tier memory system
│   └── search.py         # Knowledge search
│
├── tools/
│   ├── calculator.py     # Math calculator
│   ├── file_manager.py   # File operations
│   ├── notes.py          # Note taking
│   └── alarm.py          # Reminders
│
├── ui/
│   ├── cli_interface.py  # Terminal UI
│   └── web_interface.py  # Web UI (Flask)
│
├── config/
│   └── settings.py       # Configuration
│
├── data/                 # SQLite databases
├── models/               # Vosk speech models
└── tests/                # Unit tests
```

## 💡 Example Commands

### General
- `"Hello"` / `"Hi"` - Greeting
- `"What time is it?"` - Current time
- `"What is today's date?"` - Current date
- `"Who are you?"` - Assistant info
- `"Help"` - Show help

### Knowledge
- `"What is Python?"` - Definition lookup
- `"How to learn programming?"` - Step-by-step guide
- `"Tell me about Bangladesh"` - Knowledge search

### Tools
- `"Calculate 5 + 3 * 2"` - Math calculation
- `"Save note: buy groceries"` - Save note
- `"Show my notes"` - List notes
- `"List files"` - File manager
- `"Set alarm for 5 minutes"` - Set reminder

### Fun
- `"Tell me a joke"` - Random joke
- `"Thank you"` - Gratitude response

## 🛠️ System Requirements

- **OS:** Windows 10/11, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python:** 3.8 or higher
- **RAM:** 4GB minimum (8GB recommended)
- **Storage:** 500MB (small model) or 2GB (full model)
- **Microphone:** Required for voice mode
- **Speakers:** Required for voice output

## 📦 Dependencies

```
vosk>=0.3.45          # Offline speech recognition
pyttsx3>=2.90         # Offline text-to-speech
pyaudio>=0.2.11       # Audio I/O
flask>=2.0.0          # Web interface (optional)
```

## 🎓 How It Works (No AI Model Needed!)

NexVoice uses **rule-based intelligence** instead of heavy neural networks:

1. **Intent Detection:** Pattern matching with regex
2. **Knowledge Base:** Pre-loaded facts + SQLite storage
3. **Response Generation:** Template-based responses
4. **Learning System:** Stores interactions for improvement

This makes it:
- ⚡ **Fast** - No model loading delays
- 🔒 **Private** - Everything stays on your device
- 💾 **Lightweight** - Runs on Raspberry Pi
- 🔋 **Efficient** - Minimal battery usage

## 🗺️ Roadmap

- [x] Core voice engine (STT/TTS)
- [x] Rule-based AI brain
- [x] Memory system
- [x] Web interface
- [x] Basic tools (calc, notes, files)
- [ ] Wikipedia dump integration
- [ ] Knowledge graph
- [ ] Android APK
- [ ] Desktop application
- [ ] Multi-language support
- [ ] Custom wake words
- [ ] Plugin system

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Vosk](https://alphacephei.com/vosk/) - Offline speech recognition
- [pyttsx3](https://github.com/nateshmbhat/pyttsx3) - Offline text-to-speech
- [Flask](https://flask.palletsprojects.com/) - Web framework

---

<div align="center">
  <h3>⭐ Star this repo if you find it useful!</h3>
  <p>Built with 💙 by the NexVoice Team</p>
</div>
