"""
NexVoice AI OS - Brain Engine
Core intelligence processor with rule-based AI behavior
"""

import re
import random
import datetime
from typing import Dict, List, Optional, Tuple
from pathlib import Path

class NexBrain:
    """
    Rule-Based Intelligence Engine
    Simulates AI behavior without requiring heavy ML models
    """

    def __init__(self, memory_system):
        self.memory = memory_system
        self.intent_patterns = self._load_intents()
        self.knowledge_base = self._init_knowledge()
        self.personality = self._load_personality()
        self.tools = self._init_tools()

    def _load_intents(self) -> Dict:
        """Load intent detection patterns"""
        return {
            "greeting": {
                "patterns": [r"\b(hello|hi|hey|greetings|salam|assalamu|hola)\b"],
                "responses": [
                    "Hello! I'm NexVoice, your offline AI assistant.",
                    "Hey there! Ready to help you offline.",
                    "Greetings! What can I do for you today?"
                ]
            },
            "time": {
                "patterns": [r"\b(time|clock|hour|what time|কটা বাজে|সময়)\b"],
                "action": "get_time"
            },
            "date": {
                "patterns": [r"\b(date|day|today|month|year|কত তারিখ|দিন)\b"],
                "action": "get_date"
            },
            "weather": {
                "patterns": [r"\b(weather|temperature|rain|sunny|আবহাওয়া)\b"],
                "responses": [
                    "I'm an offline assistant, so I can't check live weather. But I can help you prepare for any weather!",
                    "Sorry, I don't have internet access for live weather data. Try checking your phone's weather app."
                ]
            },
            "calculate": {
                "patterns": [r"\b(calculate|calculator|math|sum|plus|minus|multiply|divide|\d+\s*[+\-*/]\s*\d+)\b"],
                "action": "calculate"
            },
            "definition": {
                "patterns": [r"\b(what is|define|meaning of|কি|ki|definition|explain)\b"],
                "action": "define"
            },
            "how_to": {
                "patterns": [r"\b(how to|how do|কীভাবে|কিভাবে|ki bhabe|steps|guide)\b"],
                "action": "how_to"
            },
            "file_manager": {
                "patterns": [r"\b(file|folder|directory|list files|show files|open folder)\b"],
                "action": "file_manager"
            },
            "note": {
                "patterns": [r"\b(note|memo|remember this|save note|write down|নোট)\b"],
                "action": "save_note"
            },
            "search": {
                "patterns": [r"\b(search|find|lookup|who is|where is|tell me about|অনুসন্ধান)\b"],
                "action": "search_knowledge"
            },
            "joke": {
                "patterns": [r"\b(joke|funny|laugh|humor|কৌতুক|হাসি)\b"],
                "responses": [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "Why did the computer go to the doctor? Because it had a virus!",
                    "Why do programmers prefer dark mode? Because light attracts bugs!"
                ]
            },
            "help": {
                "patterns": [r"\b(help|assist|support|commands|what can you do|সাহায্য)\b"],
                "action": "show_help"
            },
            "goodbye": {
                "patterns": [r"\b(bye|goodbye|see you|exit|quit|allah hafiz|tata|আল্লাহ হাফেজ)\b"],
                "responses": [
                    "Goodbye! Have a great day!",
                    "See you later! Stay awesome!",
                    "Bye! I'll be here whenever you need me."
                ]
            },
            "thanks": {
                "patterns": [r"\b(thanks|thank you|dhonnobad|শুক্রিয়া|ধন্যবাদ)\b"],
                "responses": [
                    "You're welcome!",
                    "My pleasure!",
                    "Anytime! That's what I'm here for."
                ]
            },
            "name": {
                "patterns": [r"\b(your name|who are you|what are you|তোমার নাম)\b"],
                "responses": [
                    "I'm NexVoice, your offline AI operating system.",
                    "I'm NexVoice - an AI assistant that works without internet."
                ]
            },
            "creator": {
                "patterns": [r"\b(who made you|creator|developer|তোমাকে কে বানিয়েছে)\b"],
                "responses": [
                    "I was created by the NexVoice AI team to provide offline intelligence.",
                    "I'm an open-source project built by developers who believe in privacy-first AI."
                ]
            },
            "status": {
                "patterns": [r"\b(status|how are you|কেমন আছো|কি অবস্থা)\b"],
                "responses": [
                    "I'm running at full capacity and ready to assist!",
                    "All systems operational! How can I help?",
                    "I'm doing great! Ready to process your requests."
                ]
            }
        }

    def _init_knowledge(self):
        """Initialize knowledge base"""
        return {
            "python": "Python is a high-level programming language known for its simplicity. It's used for web development, AI, data science, and automation.",
            "bangladesh": "Bangladesh is a South Asian country known for its rich culture, the Sundarbans, and being the world's largest delta.",
            "dhaka": "Dhaka is the capital and largest city of Bangladesh, known for its vibrant culture and historical significance.",
            "ai": "Artificial Intelligence (AI) is the simulation of human intelligence by machines, especially computer systems.",
            "computer": "A computer is an electronic device that processes data according to a set of instructions called programs.",
            "internet": "The Internet is a global network of interconnected computer networks that use standardized communication protocols.",
            "programming": "Programming is the process of creating instructions for computers using programming languages.",
            "database": "A database is an organized collection of data stored and accessed electronically.",
            "algorithm": "An algorithm is a step-by-step procedure for solving a problem or accomplishing a task.",
            "machine learning": "Machine Learning is a subset of AI where systems learn from data without being explicitly programmed."
        }

    def _load_personality(self) -> Dict:
        """Load personality traits"""
        return {
            "name": "NexVoice",
            "traits": ["helpful", "friendly", "intelligent", "patient"],
            "language_style": "casual_professional"
        }

    def _init_tools(self):
        """Initialize tool system"""
        from tools.calculator import CalculatorTool
        from tools.file_manager import FileManagerTool
        from tools.notes import NotesTool
        from tools.alarm import AlarmTool

        return {
            "calculator": CalculatorTool(),
            "file_manager": FileManagerTool(),
            "notes": NotesTool(),
            "alarm": AlarmTool()
        }

    def process(self, user_input: str) -> str:
        """Main processing pipeline"""
        if not user_input or not user_input.strip():
            return "I didn't catch that. Could you please repeat?"

        user_input = user_input.lower().strip()

        # Save to short-term memory
        self.memory.add_to_short_term("user", user_input)

        # Detect intent
        intent, confidence = self._detect_intent(user_input)

        # Process based on intent
        if intent:
            response = self._execute_intent(intent, user_input)
        else:
            response = self._fallback_response(user_input)

        # Save assistant response to memory
        self.memory.add_to_short_term("assistant", response)

        # Learn from interaction
        self._learn_from_interaction(user_input, response)

        return response

    def _detect_intent(self, text: str) -> Tuple[Optional[str], float]:
        """Detect user intent using pattern matching"""
        best_intent = None
        best_confidence = 0.0

        for intent_name, intent_data in self.intent_patterns.items():
            for pattern in intent_data.get("patterns", []):
                if re.search(pattern, text, re.IGNORECASE):
                    confidence = len(re.findall(pattern, text, re.IGNORECASE)) * 0.5 + 0.5
                    if confidence > best_confidence:
                        best_confidence = confidence
                        best_intent = intent_name

        return best_intent, best_confidence

    def _execute_intent(self, intent: str, text: str) -> str:
        """Execute action based on detected intent"""
        intent_data = self.intent_patterns[intent]

        # Check for predefined responses
        if "responses" in intent_data:
            return random.choice(intent_data["responses"])

        # Check for actions
        if "action" in intent_data:
            return self._execute_action(intent_data["action"], text)

        return "I'm not sure how to handle that yet."

    def _execute_action(self, action: str, text: str) -> str:
        """Execute specific tool actions"""

        if action == "get_time":
            now = datetime.datetime.now()
            return f"The current time is {now.strftime('%I:%M %p')}."

        elif action == "get_date":
            now = datetime.datetime.now()
            return f"Today is {now.strftime('%A, %B %d, %Y')}."

        elif action == "calculate":
            return self.tools["calculator"].execute(text)

        elif action == "define":
            return self._define_term(text)

        elif action == "how_to":
            return self._how_to_guide(text)

        elif action == "file_manager":
            return self.tools["file_manager"].execute(text)

        elif action == "save_note":
            return self.tools["notes"].save(text)

        elif action == "search_knowledge":
            return self._search_knowledge(text)

        elif action == "show_help":
            return self._show_help()

        return "Action not implemented yet."

    def _define_term(self, text: str) -> str:
        """Define a term from knowledge base"""
        # Extract potential term
        words = text.split()
        for word in words:
            clean_word = re.sub(r'[^\w\s]', '', word).lower()
            if clean_word in self.knowledge_base:
                return f"{clean_word.title()}: {self.knowledge_base[clean_word]}"

        return "I don't have a definition for that in my offline database. Would you like to teach me?"

    def _how_to_guide(self, text: str) -> str:
        """Provide step-by-step guidance"""
        if "install" in text or "setup" in text:
            return """Here's how to install NexVoice:
1. Download the repository
2. Run: pip install -r requirements.txt
3. Download Vosk model
4. Run: python app.py"""
        elif "python" in text:
            return """To learn Python:
1. Install Python from python.org
2. Learn basic syntax (variables, loops, functions)
3. Practice with small projects
4. Explore libraries like NumPy and Pandas"""
        else:
            return "I can provide step-by-step guides. What specific topic would you like to learn about?"

    def _search_knowledge(self, text: str) -> str:
        """Search knowledge base"""
        words = text.split()
        for word in words:
            clean_word = re.sub(r'[^\w\s]', '', word).lower()
            if clean_word in self.knowledge_base:
                return self.knowledge_base[clean_word]

        return "I couldn't find that in my offline knowledge base. Try asking about: Python, AI, Bangladesh, Computer, etc."

    def _fallback_response(self, text: str) -> str:
        """Handle unknown inputs"""
        fallbacks = [
            "I'm not sure I understand. Could you rephrase that?",
            "That's interesting! Can you tell me more so I can learn?",
            "I don't know that yet, but I'm always learning. What would you like to know?",
            "Hmm, that's beyond my current knowledge. Would you like to teach me?"
        ]
        return random.choice(fallbacks)

    def _learn_from_interaction(self, user_input: str, response: str):
        """Learn from user interactions"""
        # Store interaction pattern for future learning
        self.memory.store_interaction(user_input, response)

    def teach(self, term: str, definition: str):
        """Teach the AI a new term"""
        self.knowledge_base[term.lower()] = definition
        self.memory.store_knowledge(term, definition)
        return f"Got it! I've learned about '{term}'."

    def status(self):
        return f"Active ({len(self.intent_patterns)} intents, {len(self.knowledge_base)} facts)"

    def shutdown(self):
        """Cleanup"""
        print("🧠 Brain engine shutting down...")
