"""
NexVoice AI OS - CLI Interface
Command Line Interface for terminal interaction
"""

import sys
import os
from datetime import datetime

class CLIInterface:
    """Command Line Interface"""

    def __init__(self, brain, voice, memory):
        self.brain = brain
        self.voice = voice
        self.memory = memory
        self.running = False

    def run(self):
        """Run CLI loop"""
        self.running = True

        print("\n" + "="*60)
        print("   NEXVOICE AI OS - Command Line Interface")
        print("   Type 'help' for commands, 'exit' to quit")
        print("="*60 + "\n")

        while self.running:
            try:
                user_input = input("You > ").strip()

                if not user_input:
                    continue

                # Handle special commands
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    self.running = False
                    print("Goodbye!")
                    break

                if user_input.lower() == 'help':
                    self._show_help()
                    continue

                if user_input.lower() == 'stats':
                    self._show_stats()
                    continue

                if user_input.lower() == 'voice':
                    self._voice_mode()
                    continue

                if user_input.lower().startswith('teach '):
                    self._teach_mode(user_input[6:])
                    continue

                # Process normal input
                response = self.brain.process(user_input)
                print(f"NexVoice > {response}")

                # Optional voice output
                if self.voice.tts_available:
                    speak_choice = input("Speak response? (y/n): ").lower()
                    if speak_choice == 'y':
                        self.voice.speak(response)

            except KeyboardInterrupt:
                print("\n\nUse 'exit' to quit properly.")
            except Exception as e:
                print(f"Error: {e}")

    def _show_help(self):
        """Show help menu"""
        help_text = """
Available Commands:
  help          - Show this help menu
  stats         - Show system statistics
  voice         - Enter voice input mode
  teach <term>  - Teach NexVoice a new term
  exit/quit     - Exit the application

Example Queries:
  "What is Python?"
  "Calculate 5 + 3"
  "What time is it?"
  "Tell me a joke"
  "Save note: buy milk"
  "Who are you?"
        """
        print(help_text)

    def _show_stats(self):
        """Show system statistics"""
        stats = self.memory.get_stats()
        print("\n--- System Statistics ---")
        print(f"Total Conversations: {stats['total_conversations']}")
        print(f"Knowledge Facts: {stats['total_knowledge']}")
        print(f"Saved Notes: {stats['total_notes']}")
        print(f"Total Interactions: {stats['total_interactions']}")
        print(f"Short-term Memory: {stats['short_term_size']} items")
        print(f"Personality Keys: {stats['personality_keys']}")
        print("-------------------------\n")

    def _voice_mode(self):
        """Temporary voice input mode"""
        if not self.voice.stt_available:
            print("Voice input not available.")
            return

        print("\n🎙️  Voice mode active. Speak now...")
        text = self.voice.listen_once()
        if text:
            print(f"You said: {text}")
            response = self.brain.process(text)
            print(f"NexVoice: {response}")
            self.voice.speak(response)
        else:
            print("No speech detected.")

    def _teach_mode(self, text: str):
        """Teach NexVoice new knowledge"""
        parts = text.split(" means ", 1)
        if len(parts) == 2:
            term, definition = parts
            result = self.brain.teach(term.strip(), definition.strip())
            print(result)
        else:
            print("Format: teach <term> means <definition>")
            print("Example: teach Python means a programming language")
