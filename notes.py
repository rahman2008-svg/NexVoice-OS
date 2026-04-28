"""
NexVoice AI OS - Notes Tool
Voice note taking and management
"""

import re
from datetime import datetime
from core.memory import NexMemory

class NotesTool:
    """Voice-controlled note taking"""

    def __init__(self):
        self.memory = NexMemory()

    def save(self, text: str) -> str:
        """Save a note from voice command"""
        # Extract note content
        note_text = self._extract_note(text)

        if not note_text:
            return "I couldn't understand what to save. Try: 'save note: buy groceries'"

        # Generate title from first few words
        title = " ".join(note_text.split()[:5]) + "..."

        note_id = self.memory.save_note(title, note_text)
        return f"Note saved! (ID: {note_id})\nContent: {note_text[:100]}..."

    def list_notes(self) -> str:
        """List all notes"""
        notes = self.memory.get_notes()
        if not notes:
            return "No notes found."

        result = "Your notes:\n"
        for note in notes[:10]:  # Show last 10
            result += f"\n📝 {note['title']}\n   {note['content'][:80]}...\n"
        return result

    def search_notes(self, query: str) -> str:
        """Search notes"""
        # This would search through notes
        return "Note search feature - implement with memory.search_knowledge()"

    def _extract_note(self, text: str) -> str:
        """Extract note content from command"""
        # Remove command words
        text = text.lower()
        text = text.replace("save note", "").replace("note", "").replace("remember", "")
        text = text.replace("write down", "").replace("memo", "")
        text = text.strip(" :-")
        return text
