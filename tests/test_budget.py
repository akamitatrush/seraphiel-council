import unittest
from council.core.budget import Budget, BudgetBook

class TestBudget(unittest.TestCase):
    def test_soft_budget_defaults_to_80_percent(self):
        b = Budget(name="a", max_budget=5.0)
        self.assertEqual(b.soft_budget, 4.0)
    def test_spend_and_remaining(self):
        b = Budget(name="a", max_budget=5.0)
        b.spend(1.5, tokens=10)
        self.assertEqual(b.spent, 1.5)
        self.assertEqual(b.remaining, 3.5)
        self.assertEqual(b.tokens_used, 10)
    def test_exceeding_raises(self):
        b = Budget(name="a", max_budget=1.0)
        with self.assertRaises(ValueError):
            b.spend(1.01)
    def test_reserve_rejects_unaffordable(self):
        b = Budget(name="a", max_budget=1.0)
        b.spend(0.9)
        self.assertFalse(b.reserve(0.2))
        self.assertTrue(b.reserve(0.05))
    def test_book_creates_agent_budget(self):
        book = BudgetBook(project=Budget(name="p", max_budget=10.0))
        self.assertEqual(book.agent_budget("Mary").name, "Mary")

if __name__ == "__main__":
    unittest.main()
