# 🚀 NexVoice AI OS - Quick Start Guide

## ⚡ 5-Minute Setup

### Step 1: Install Python Dependencies
```bash
pip install vosk pyttsx3 pyaudio flask
```

### Step 2: Download Speech Model
```bash
# Small model (40MB) - Recommended for testing
wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
unzip vosk-model-small-en-us-0.15.zip -d models/

# OR run automated setup
python setup.py
```

### Step 3: Run It!
```bash
# Terminal mode
python app.py --mode cli

# Web mode (open browser to http://localhost:8080)
python app.py --mode web

# Full voice mode
python app.py --mode voice
```

---

## 🎯 First Commands to Try

| Command | What Happens |
|---------|-------------|
| `hello` | AI greets you |
| `what time is it` | Shows current time |
| `calculate 25 * 4` | Math calculation |
| `what is python` | Knowledge lookup |
| `save note: buy milk` | Saves a note |
| `tell me a joke` | Random joke |
| `help` | Shows all commands |

---

## 🗣️ Voice Mode Commands

Say: **"Hey NexVoice"** → Wait for response → Say your command

Examples:
- "Hey NexVoice, what time is it?"
- "Hey NexVoice, calculate 100 divided by 5"
- "Hey NexVoice, tell me about Bangladesh"

---

## 🌐 Web Interface

When running in web mode, open your browser to:
```
http://localhost:8080
```

Features:
- ChatGPT-style dark UI
- Voice input button (microphone)
- Real-time responses
- Mobile responsive

---

## 🛠️ Adding Custom Knowledge

Teach NexVoice new things:
```
You > teach Machine Learning means AI that learns from data
NexVoice > Got it! I've learned about 'Machine Learning'.
```

Or edit `core/brain.py` and add to `self.knowledge_base`:
```python
"your_topic": "Your custom definition here",
```

---

## 📱 Next Steps

1. **Add Wikipedia Dump**: Download and process Wikipedia for massive knowledge
2. **Train Custom Intents**: Add more patterns in `core/brain.py`
3. **Build Android App**: Use Kivy or BeeWare to package
4. **Add More Tools**: Extend the tools/ directory
5. **Customize Personality**: Modify responses and traits

---

## ❓ Troubleshooting

**"Vosk model not found"**
→ Download model from https://alphacephei.com/vosk/models and extract to `models/`

**"PyAudio not installing"**
→ On Ubuntu: `sudo apt-get install portaudio19-dev`
→ On macOS: `brew install portaudio`
→ On Windows: Use pre-built wheel

**"No voice output"**
→ Check system volume
→ Try: `python -c "import pyttsx3; e=pyttsx3.init(); e.say('test'); e.runAndWait()"`

---

## 💡 Pro Tips

- Use **CLI mode** for development and testing
- Use **Web mode** for demo and sharing
- Use **Voice mode** for hands-free operation
- The system learns from interactions - use it more, it gets better!

---

**Ready to build the future of offline AI? Let's go! 🚀**
