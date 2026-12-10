import unittest
from council.core.blackboard import Blackboard

class TestBlackboard(unittest.TestCase):
    def test_add_and_tokens(self):
        b = Blackboard(max_tokens=100)
        b.add("Mary", "brief", "x" * 40)
        self.assertEqual(len(b.entries), 1)
        self.assertGreater(b.tokens_used, 0)
    def test_compaction_at_80_percent(self):
        b = Blackboard(max_tokens=100)
        for i in range(10):
            b.add(f"Agente{i}", "code", "x" * 40)
        self.assertTrue(b.needs_compaction())
        b.compact()
        self.assertEqual(b.entries[0].kind, "summary")
        self.assertLessEqual(len(b.entries), 2)

if __name__ == "__main__":
    unittest.main()
