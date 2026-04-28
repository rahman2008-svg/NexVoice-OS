"""
NexVoice AI OS - Web Interface
ChatGPT-style web UI using Flask
"""

import os
import json
from datetime import datetime

class WebInterface:
    """Web-based Chat Interface"""

    def __init__(self, brain, voice, memory):
        self.brain = brain
        self.voice = voice
        self.memory = memory

    def run(self, host="0.0.0.0", port=8080):
        """Start web server"""
        try:
            from flask import Flask, render_template, request, jsonify

            app = Flask(__name__, 
                       template_folder='templates',
                       static_folder='static')

            @app.route('/')
            def index():
                return self._get_html()

            @app.route('/api/chat', methods=['POST'])
            def chat():
                data = request.json
                user_message = data.get('message', '')

                if not user_message:
                    return jsonify({"error": "No message provided"}), 400

                response = self.brain.process(user_message)

                return jsonify({
                    "response": response,
                    "timestamp": datetime.now().isoformat()
                })

            @app.route('/api/stats')
            def stats():
                return jsonify(self.memory.get_stats())

            @app.route('/api/voice', methods=['POST'])
            def voice_input():
                if not self.voice.stt_available:
                    return jsonify({"error": "Voice not available"}), 503

                text = self.voice.listen_once()
                if text:
                    response = self.brain.process(text)
                    return jsonify({
                        "input": text,
                        "response": response
                    })
                return jsonify({"error": "No speech detected"}), 400

            print(f"\n🌐 Web interface starting at http://{host}:{port}")
            print("   Press Ctrl+C to stop\n")
            app.run(host=host, port=port, debug=False)

        except ImportError:
            print("❌ Flask not installed. Run: pip install flask")
            print("   Or use CLI mode: python app.py --mode cli")

    def _get_html(self):
        """Return HTML for the web interface"""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NexVoice AI OS</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            background: #0f0f0f;
            color: #e0e0e0;
            font-family: 'Segoe UI', system-ui, sans-serif;
            height: 100vh;
            display: flex;
            flex-direction: column;
        }
        .header {
            background: #1a1a2e;
            padding: 15px 20px;
            border-bottom: 2px solid #16213e;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .header h1 {
            color: #00d4ff;
            font-size: 1.5em;
        }
        .status {
            margin-left: auto;
            padding: 5px 12px;
            background: #0f3460;
            border-radius: 15px;
            font-size: 0.8em;
            color: #00d4ff;
        }
        .chat-container {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        .message {
            max-width: 80%;
            padding: 12px 16px;
            border-radius: 12px;
            animation: fadeIn 0.3s ease;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .user-message {
            align-self: flex-end;
            background: #0f3460;
            color: #fff;
        }
        .bot-message {
            align-self: flex-start;
            background: #1a1a2e;
            border: 1px solid #16213e;
        }
        .input-area {
            padding: 20px;
            background: #1a1a2e;
            border-top: 2px solid #16213e;
            display: flex;
            gap: 10px;
        }
        .input-area input {
            flex: 1;
            padding: 12px 16px;
            border: 1px solid #16213e;
            border-radius: 8px;
            background: #0f0f0f;
            color: #e0e0e0;
            font-size: 1em;
        }
        .input-area input:focus {
            outline: none;
            border-color: #00d4ff;
        }
        .input-area button {
            padding: 12px 24px;
            background: #0f3460;
            color: #00d4ff;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s;
        }
        .input-area button:hover {
            background: #00d4ff;
            color: #0f0f0f;
        }
        .voice-btn {
            background: #e94560 !important;
            color: #fff !important;
        }
        .typing {
            display: flex;
            gap: 4px;
            padding: 8px;
        }
        .typing-dot {
            width: 8px;
            height: 8px;
            background: #00d4ff;
            border-radius: 50%;
            animation: typing 1.4s infinite;
        }
        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }
        @keyframes typing {
            0%, 60%, 100% { transform: translateY(0); }
            30% { transform: translateY(-10px); }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🚀 NexVoice AI OS</h1>
        <span style="color:#888">Offline Intelligence</span>
        <div class="status">● Online</div>
    </div>

    <div class="chat-container" id="chatContainer">
        <div class="message bot-message">
            Hello! I'm NexVoice, your offline AI assistant. How can I help you today?
        </div>
    </div>

    <div class="input-area">
        <input type="text" id="userInput" placeholder="Type your message..." 
               onkeypress="if(event.key==='Enter') sendMessage()">
        <button onclick="sendMessage()">Send</button>
        <button class="voice-btn" onclick="startVoice()">🎤</button>
    </div>

    <script>
        const chatContainer = document.getElementById('chatContainer');
        const userInput = document.getElementById('userInput');

        function addMessage(text, isUser) {
            const div = document.createElement('div');
            div.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
            div.textContent = text;
            chatContainer.appendChild(div);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function showTyping() {
            const div = document.createElement('div');
            div.className = 'message bot-message typing';
            div.id = 'typing';
            div.innerHTML = '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>';
            chatContainer.appendChild(div);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function hideTyping() {
            const typing = document.getElementById('typing');
            if (typing) typing.remove();
        }

        async function sendMessage() {
            const text = userInput.value.trim();
            if (!text) return;

            addMessage(text, true);
            userInput.value = '';
            showTyping();

            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({message: text})
                });
                const data = await response.json();
                hideTyping();
                addMessage(data.response, false);
            } catch (error) {
                hideTyping();
                addMessage('Sorry, I encountered an error.', false);
            }
        }

        async function startVoice() {
            addMessage('🎤 Listening...', true);
            try {
                const response = await fetch('/api/voice', {method: 'POST'});
                const data = await response.json();
                if (data.input) {
                    addMessage(data.input, true);
                    addMessage(data.response, false);
                }
            } catch (error) {
                addMessage('Voice input not available.', false);
            }
        }
    </script>
</body>
</html>
        """
