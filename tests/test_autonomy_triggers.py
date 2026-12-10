import unittest
from council.core.autonomy import requires_approval, can_act_alone, level_name
from council.core.triggers import TriggerEngine

class TestAutonomy(unittest.TestCase):
    def test_l1_needs_approval(self):
        self.assertTrue(requires_approval(1, "code"))
        self.assertTrue(requires_approval(1, "deploy"))
    def test_deploy_always_needs_human(self):
        self.assertTrue(requires_approval(3, "deploy"))
        self.assertFalse(can_act_alone(3, "deploy", safe_task=True))
    def test_l3_safe_task_can_act(self):
        self.assertTrue(can_act_alone(3, "code", safe_task=True))
    def test_level_name(self):
        self.assertEqual(level_name(1), "Assistido")

class TestTriggers(unittest.TestCase):
    def test_qa_bug_triggers_dev(self):
        t = TriggerEngine()
        self.assertIn("disparar_dev_corrigir", t.evaluate("qa_bug_found"))
    def test_online_failure_falls_back_offline(self):
        t = TriggerEngine()
        self.assertIn("fallback_offline_ollama", t.evaluate("online_failed"))
    def test_escalation_after_7_failures(self):
        t = TriggerEngine()
        for _ in range(7):
            t.evaluate("agent_stuck")
        self.assertTrue(t.should_escalate())
    def test_arch_escalation_after_2(self):
        t = TriggerEngine()
        t.evaluate("arch_failure")
        t.evaluate("arch_failure")
        self.assertTrue(t.should_escalate())

if __name__ == "__main__":
    unittest.main()
