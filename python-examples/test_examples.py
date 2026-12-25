import importlib
import unittest
from decimal import Decimal

temp = importlib.import_module("01_temperature")
words = importlib.import_module("02_word_count")
budget = importlib.import_module("03_budget")

class Examples(unittest.TestCase):
    def test_freezing(self):
        self.assertEqual(temp.c_to_f(0), 32)
    def test_boiling(self):
        self.assertEqual(temp.f_to_c(212), 100)
    def test_negative(self):
        self.assertEqual(temp.c_to_f(-40), -40)
    def test_words(self):
        self.assertEqual(words.count_words("Hello hello عالم عالم"), {"hello": 2, "عالم": 2})
    def test_empty(self):
        self.assertEqual(words.count_words(" "), {})
    def test_budget(self):
        self.assertEqual(budget.remaining("10.30", ["0.10", "0.20"]), Decimal("10.00"))
    def test_negative_expense(self):
        with self.assertRaises(ValueError):
            budget.remaining(10, [-1])
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            budget.remaining("NaN", [])

if __name__ == "__main__":
    unittest.main()
