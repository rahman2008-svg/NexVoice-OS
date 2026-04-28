"""
NexVoice AI OS - Memory System
3-Tier Memory: Short-term, Long-term (SQLite), Personality
"""

import sqlite3
import threading
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
from collections import deque

class NexMemory:
    """
    Advanced Memory System
    - Short-term: Current conversation context
    - Long-term: SQLite database for persistent storage
    - Personality: User preferences and habits
    """

    def __init__(self, db_path: str = None):
        self.db_path = db_path or "data/memory.db"
        self.short_term = deque(maxlen=50)
        self.personality = {}
        self.lock = threading.Lock()

        self._init_database()
        self._load_personality()

    def _init_database(self):
        """Initialize SQLite database"""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    speaker TEXT,
                    message TEXT,
                    intent TEXT,
                    sentiment REAL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS knowledge (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    term TEXT UNIQUE,
                    definition TEXT,
                    category TEXT,
                    source TEXT,
                    learned_date TEXT,
                    confidence REAL DEFAULT 1.0
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_preferences (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE,
                    value TEXT,
                    updated_date TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    content TEXT,
                    category TEXT,
                    created_date TEXT,
                    updated_date TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS interactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_input TEXT,
                    assistant_response TEXT,
                    intent TEXT,
                    timestamp TEXT,
                    feedback INTEGER
                )
            """)

            conn.commit()

    def _load_personality(self):
        """Load user personality/preferences"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT key, value FROM user_preferences")
            for row in cursor.fetchall():
                self.personality[row[0]] = row[1]

    def add_to_short_term(self, speaker: str, message: str):
        """Add to short-term memory"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "speaker": speaker,
            "message": message
        }
        self.short_term.append(entry)

    def get_short_term(self, limit: int = 10) -> List[Dict]:
        """Get recent short-term memory"""
        return list(self.short_term)[-limit:]

    def store_interaction(self, user_input: str, response: str, intent: str = None):
        """Store interaction for learning"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO interactions (user_input, assistant_response, intent, timestamp)
                    VALUES (?, ?, ?, ?)
                """, (user_input, response, intent, datetime.now().isoformat()))
                conn.commit()

    def store_knowledge(self, term: str, definition: str, category: str = "general"):
        """Store learned knowledge"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT OR REPLACE INTO knowledge (term, definition, category, learned_date, confidence)
                    VALUES (?, ?, ?, ?, ?)
                """, (term, definition, category, datetime.now().isoformat(), 1.0))
                conn.commit()

    def search_knowledge(self, query: str) -> List[Dict]:
        """Search knowledge base"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM knowledge 
                WHERE term LIKE ? OR definition LIKE ?
                ORDER BY confidence DESC
            """, (f"%{query}%", f"%{query}%"))
            return [dict(row) for row in cursor.fetchall()]

    def save_preference(self, key: str, value: str):
        """Save user preference"""
        with self.lock:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT OR REPLACE INTO user_preferences (key, value, updated_date)
                    VALUES (?, ?, ?)
                """, (key, value, datetime.now().isoformat()))
                conn.commit()
            self.personality[key] = value

    def get_preference(self, key: str) -> Optional[str]:
        """Get user preference"""
        return self.personality.get(key)

    def save_note(self, title: str, content: str, category: str = "general"):
        """Save a note"""
        now = datetime.now().isoformat()
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO notes (title, content, category, created_date, updated_date)
                VALUES (?, ?, ?, ?, ?)
            """, (title, content, category, now, now))
            conn.commit()
            return cursor.lastrowid

    def get_notes(self, category: str = None) -> List[Dict]:
        """Get all notes or notes by category"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            if category:
                cursor.execute("SELECT * FROM notes WHERE category = ? ORDER BY updated_date DESC", (category,))
            else:
                cursor.execute("SELECT * FROM notes ORDER BY updated_date DESC")
            return [dict(row) for row in cursor.fetchall()]

    def get_conversation_history(self, limit: int = 50) -> List[Dict]:
        """Get conversation history"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM conversations 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

    def clear_short_term(self):
        """Clear short-term memory"""
        self.short_term.clear()

    def save(self):
        """Save all memory to disk"""
        print("Memory saved to database")

    def get_stats(self) -> Dict:
        """Get memory statistics"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            stats = {}

            cursor.execute("SELECT COUNT(*) FROM conversations")
            stats["total_conversations"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM knowledge")
            stats["total_knowledge"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM notes")
            stats["total_notes"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM interactions")
            stats["total_interactions"] = cursor.fetchone()[0]

            stats["short_term_size"] = len(self.short_term)
            stats["personality_keys"] = len(self.personality)

            return stats

    def status(self):
        stats = self.get_stats()
        return f"Active ({stats['total_knowledge']} facts, {stats['total_notes']} notes)"
