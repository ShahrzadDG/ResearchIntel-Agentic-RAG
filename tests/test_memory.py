import unittest
from researchintel.memory import ResearchMemory

class MemoryTests(unittest.TestCase):
    def test_window(self):
        memory = ResearchMemory(window=2)
        memory.remember("old question", "old answer")
        memory.remember("new question", "new answer")
        self.assertNotIn("old question", memory.conversation())
        self.assertIn("new answer", memory.conversation())
