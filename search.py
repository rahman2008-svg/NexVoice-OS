"""
NexVoice AI OS - Search Engine
Offline knowledge search with fuzzy matching and ranking
"""

import sqlite3
import re
from difflib import SequenceMatcher
from typing import List, Dict
from pathlib import Path

class KnowledgeSearch:
    """
    Offline Search Engine
    - Fuzzy string matching
    - Keyword extraction
    - Result ranking
    """

    def __init__(self, db_path: str = "data/knowledge.db"):
        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize search database"""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS articles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    content TEXT,
                    category TEXT,
                    keywords TEXT,
                    source TEXT,
                    added_date TEXT
                )
            """)
            conn.commit()

    def add_article(self, title: str, content: str, category: str = "general", 
                   keywords: str = None, source: str = "user"):
        """Add article to knowledge base"""
        if not keywords:
            keywords = self._extract_keywords(content)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO articles (title, content, category, keywords, source, added_date)
                VALUES (?, ?, ?, ?, ?, datetime('now'))
            """, (title, content, category, keywords, source))
            conn.commit()

    def search(self, query: str, limit: int = 5) -> List[Dict]:
        """Search knowledge base with ranking"""
        results = []

        # Exact match search
        exact_results = self._exact_search(query, limit)
        results.extend(exact_results)

        # Fuzzy search if not enough results
        if len(results) < limit:
            fuzzy_results = self._fuzzy_search(query, limit - len(results))
            results.extend(fuzzy_results)

        # Remove duplicates and sort by relevance
        seen = set()
        unique_results = []
        for r in results:
            if r['id'] not in seen:
                seen.add(r['id'])
                unique_results.append(r)

        return unique_results[:limit]

    def _exact_search(self, query: str, limit: int) -> List[Dict]:
        """Exact keyword search"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM articles 
                WHERE title LIKE ? OR content LIKE ? OR keywords LIKE ?
                LIMIT ?
            """, (f"%{query}%", f"%{query}%", f"%{query}%", limit))
            return [dict(row) for row in cursor.fetchall()]

    def _fuzzy_search(self, query: str, limit: int) -> List[Dict]:
        """Fuzzy matching search"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM articles")
            all_articles = [dict(row) for row in cursor.fetchall()]

        # Calculate similarity scores
        scored = []
        for article in all_articles:
            title_sim = SequenceMatcher(None, query.lower(), article['title'].lower()).ratio()
            content_sim = SequenceMatcher(None, query.lower(), article['content'].lower()).ratio()
            max_sim = max(title_sim, content_sim)

            if max_sim > 0.3:  # Minimum threshold
                article['relevance'] = max_sim
                scored.append(article)

        # Sort by relevance
        scored.sort(key=lambda x: x['relevance'], reverse=True)
        return scored[:limit]

    def _extract_keywords(self, text: str) -> str:
        """Extract keywords from text"""
        words = re.findall(r'[a-zA-Z]{4,}', text.lower())
        stop_words = {'this', 'that', 'with', 'from', 'they', 'have', 'will', 'been', 'their', 'what'}
        keywords = [w for w in words if w not in stop_words]
        return ', '.join(list(set(keywords))[:10])

    def get_categories(self) -> List[str]:
        """Get all categories"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT category FROM articles")
            return [row[0] for row in cursor.fetchall()]

    def get_stats(self) -> Dict:
        """Get search database stats"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM articles")
            total = cursor.fetchone()[0]

            cursor.execute("SELECT category, COUNT(*) FROM articles GROUP BY category")
            categories = {row[0]: row[1] for row in cursor.fetchall()}

            return {"total_articles": total, "categories": categories}
