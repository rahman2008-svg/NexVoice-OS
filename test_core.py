"""
NexVoice AI OS - Unit Tests
"""

import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from core.brain import NexBrain
from core.memory import NexMemory
from tools.calculator import CalculatorTool

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = CalculatorTool()

    def test_basic_math(self):
        result = self.calc._safe_eval("5 + 3")
        self.assertEqual(result, 8)

    def test_complex_math(self):
        result = self.calc._safe_eval("10 * 2 + 5")
        self.assertEqual(result, 25)

class TestBrain(unittest.TestCase):
    def setUp(self):
        self.memory = NexMemory(db_path=":memory:")
        self.brain = NexBrain(self.memory)

    def test_greeting(self):
        response = self.brain.process("hello")
        self.assertIn("NexVoice", response)

    def test_time(self):
        response = self.brain.process("what time is it")
        self.assertIn("time", response.lower())

if __name__ == '__main__':
    unittest.main()
