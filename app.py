#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║                    NEXVOICE AI OS v1.0                          ║
║         Offline Voice AI Operating System                        ║
║  "Internet-independent knowledge, voice, work & learning"       ║
╚══════════════════════════════════════════════════════════════════╝

Author: NexVoice Team
License: MIT
Version: 1.0.0
"""

import sys
import os
import threading
import signal
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

from core.brain import NexBrain
from core.voice import NexVoice
from core.memory import NexMemory
from ui.cli_interface import CLIInterface
from ui.web_interface import WebInterface
from config.settings import Config

class NexVoiceOS:
    """Main OS Controller - The Heart of NexVoice"""

    def __init__(self):
        print("🚀 Initializing NexVoice AI OS...")
        self.config = Config()
        self.memory = NexMemory()
        self.brain = NexBrain(self.memory)
        self.voice = NexVoice(self.config)
        self.running = False
        self.mode = "cli"  # cli, web, voice

        # Setup signal handlers
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

    def _signal_handler(self, signum, frame):
        """Graceful shutdown"""
        print("
🛑 Shutdown signal received...")
        self.shutdown()
        sys.exit(0)

    def boot(self):
        """Boot sequence - like a real OS"""
        print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     ███╗   ██╗███████╗██╗  ██╗██╗   ██╗ ██████╗ ██╗ ██████╗ ║
    ║     ████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔═══██╗██║██╔════╝ ║
    ║     ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║██║   ██║██║██║      ║
    ║     ██║╚██╗██║██╔══╝   ██╔██╗ ╚██╗ ██╔╝██║   ██║██║██║      ║
    ║     ██║ ╚████║███████╗██╔╝ ██╗ ╚████╔╝ ╚██████╔╝██║╚██████╗ ║
    ║     ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝  ╚═══╝   ╚═════╝ ╚═╝ ╚═════╝ ║
    ║                                                              ║
    ║              AI VOICE OPERATING SYSTEM v1.0                  ║
    ║              "Offline Intelligence, Infinite Power"          ║
    ╚══════════════════════════════════════════════════════════════╝
        """)

        print("🔧 Loading subsystems...")
        print(f"   📊 Memory System: {self.memory.status()}")
        print(f"   🧠 Brain Engine: {self.brain.status()}")
        print(f"   🎤 Voice Engine: {self.voice.status()}")
        print(f"   ⚙️  Config: {self.config.status()}")
        print("
✅ System Ready!")
        print("💡 Say 'Hey NexVoice' or type 'help' to begin
")

    def run_cli(self):
        """Run in Command Line Interface mode"""
        self.mode = "cli"
        self.boot()
        interface = CLIInterface(self.brain, self.voice, self.memory)
        interface.run()

    def run_web(self, host="0.0.0.0", port=8080):
        """Run in Web Interface mode"""
        self.mode = "web"
        self.boot()
        interface = WebInterface(self.brain, self.voice, self.memory)
        interface.run(host=host, port=port)

    def run_voice(self):
        """Run in Full Voice Mode (hands-free)"""
        self.mode = "voice"
        self.boot()
        print("🎙️  Voice mode active - Listening for 'Hey NexVoice'...")
        self.voice.start_listening(self._voice_callback)

    def _voice_callback(self, text):
        """Callback for voice commands"""
        if not text:
            return
        print(f"🎤 You said: {text}")
        response = self.brain.process(text)
        print(f"🤖 NexVoice: {response}")
        self.voice.speak(response)

    def shutdown(self):
        """Graceful shutdown sequence"""
        print("
🔌 Shutting down NexVoice OS...")
        self.voice.shutdown()
        self.memory.save()
        self.brain.shutdown()
        print("👋 Goodbye!")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="NexVoice AI OS")
    parser.add_argument("--mode", choices=["cli", "web", "voice"], 
                       default="cli", help="Run mode")
    parser.add_argument("--host", default="0.0.0.0", help="Web host")
    parser.add_argument("--port", type=int, default=8080, help="Web port")

    args = parser.parse_args()

    os_system = NexVoiceOS()

    try:
        if args.mode == "cli":
            os_system.run_cli()
        elif args.mode == "web":
            os_system.run_web(args.host, args.port)
        elif args.mode == "voice":
            os_system.run_voice()
    except KeyboardInterrupt:
        os_system.shutdown()
    except Exception as e:
        print(f"❌ Error: {e}")
        os_system.shutdown()

if __name__ == "__main__":
    main()
