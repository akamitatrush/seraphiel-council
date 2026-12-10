import unittest
from council.providers.base import MODELS, models_by_kind, StubProvider
from council.providers.ollama import OllamaProvider
from council.providers.litellm_stub import LiteLLMStub
from council.providers.registry import fallback_chain
from council.judges.anonymous import anonymize, judge_anonymously
from council.agents.loader import load_roles

class TestProviders(unittest.TestCase):
    def test_registry_has_online_offline_aggregators(self):
        self.assertIn("gpt-5", MODELS)
        self.assertIn("llama-3.3", models_by_kind("local"))
        self.assertIn("openrouter", models_by_kind("aggregator"))
        self.assertGreaterEqual(len(MODELS), 30)
    def test_stub_never_invents(self):
        self.assertIn("stub", StubProvider().complete("[Mary] oi"))
    def test_ollama_unavailable_without_server(self):
        with self.assertRaises(RuntimeError):
            OllamaProvider().complete("oi")
    def test_litellm_requires_key(self):
        with self.assertRaises(RuntimeError):
            LiteLLMStub().complete("oi")
    def test_fallback_chain_modes(self):
        self.assertEqual(fallback_chain("local-only")[0].name, "ollama")
        self.assertEqual(fallback_chain("online-first")[-1].name, "ollama")
        with self.assertRaises(ValueError):
            fallback_chain("nunca")

class TestJudgesRoles(unittest.TestCase):
    def test_anonymize_hides_author(self):
        out = anonymize([{"role": "Mary", "text": "x"}])
        self.assertEqual(out[0]["label"], "A")
        self.assertNotIn("Mary", out[0])
    def test_judge_scores(self):
        j = judge_anonymously([{"role": "Mary", "step": "code", "text": "x" * 100}])
        self.assertEqual(j[0]["score"], 3)  # 1 base + 1 length + 1 not-a-stub
    def test_roles_yaml_has_8_roles(self):
        roles = load_roles()
        self.assertEqual(len(roles), 8)
        self.assertIn("Mary", [r["name"] for r in roles])

if __name__ == "__main__":
    unittest.main()
