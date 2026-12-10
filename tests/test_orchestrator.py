import unittest
from council.core.orchestrator import Orchestrator

class TestOrchestrator(unittest.TestCase):
    def test_run_leve_returns_synthesis(self):
        r = Orchestrator(mode="leve", council_name="dev").run("Teste?")
        self.assertIn("Síntese do Seraphiel", r["synthesis"])
        self.assertEqual(r["mode"], "leve")
        self.assertTrue(r["needs_human_approval"])
        self.assertEqual(len(r["answers"]), 3)
    def test_run_completo_has_more_steps(self):
        r = Orchestrator(mode="completo", council_name="dev").run("Teste?")
        self.assertEqual(len(r["answers"]), 7)
    def test_unknown_council_raises(self):
        with self.assertRaises(ValueError):
            Orchestrator(council_name="inexistente")
    def test_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            Orchestrator(mode="inexistente")

if __name__ == "__main__":
    unittest.main()
