"""
NexVoice AI OS - API Server
REST API for external integrations
"""

from flask import Flask, request, jsonify
from datetime import datetime

class NexAPI:
    """REST API for NexVoice OS"""

    def __init__(self, brain, voice, memory):
        self.brain = brain
        self.voice = voice
        self.memory = memory
        self.app = Flask(__name__)
        self._setup_routes()

    def _setup_routes(self):
        """Setup API routes"""

        @self.app.route('/api/v1/chat', methods=['POST'])
        def chat():
            data = request.json
            message = data.get('message', '')
            if not message:
                return jsonify({"error": "No message provided"}), 400
            response = self.brain.process(message)
            return jsonify({
                "response": response,
                "timestamp": datetime.now().isoformat()
            })

        @self.app.route('/api/v1/stats', methods=['GET'])
        def stats():
            return jsonify(self.memory.get_stats())

        @self.app.route('/api/v1/memory', methods=['GET'])
        def memory():
            return jsonify(self.memory.get_short_term())

        @self.app.route('/api/v1/notes', methods=['GET', 'POST'])
        def notes():
            if request.method == 'GET':
                return jsonify(self.memory.get_notes())
            else:
                data = request.json
                note_id = self.memory.save_note(
                    data.get('title', ''),
                    data.get('content', ''),
                    data.get('category', 'general')
                )
                return jsonify({"id": note_id, "status": "created"})

    def run(self, host='0.0.0.0', port=5000):
        """Start API server"""
        print(f"API server starting on http://{host}:{port}")
        self.app.run(host=host, port=port, debug=False)
