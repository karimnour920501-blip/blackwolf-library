"""اختبارات وحدة لدفعة البرامج العملية الثانية (04 إلى 06)."""

from decimal import Decimal
import importlib.util
from pathlib import Path
import string
import unittest

BASE = Path(__file__).resolve().parent


def _load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, BASE / filename)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


pw_mod = _load("04_password_generator.py", "pw_mod")
csv_mod = _load("05_csv_summary.py", "csv_mod")
inv_mod = _load("06_invoice_calculator.py", "inv_mod")


class TestBatch02(unittest.TestCase):
    def test_password_length_and_classes(self):
        pwd = pw_mod.generate_password(20)
        self.assertEqual(len(pwd), 20)
        self.assertTrue(any(c in string.ascii_lowercase for c in pwd))
        self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
        self.assertTrue(any(c in string.digits for c in pwd))
        self.assertTrue(any(c in "!@#$%^&*()-_=+[]{}?" for c in pwd))

    def test_password_rejects_short_or_bool_length(self):
        with self.assertRaises(ValueError):
            pw_mod.generate_password(6)
        with self.assertRaises(ValueError):
            pw_mod.generate_password(True)  # type: ignore[arg-type]

    def test_password_lowercase_only(self):
        pwd = pw_mod.generate_password(12, use_upper=False, use_digits=False, use_symbols=False)
        self.assertEqual(len(pwd), 12)
        self.assertTrue(all(c in string.ascii_lowercase for c in pwd))

    def test_csv_summary_skips_invalid_rows(self):
        data = "item,price\nA,10.50\nB,20.00\nC,oops\nD,\nE,9.50\n"
        result = csv_mod.summarize_csv_column(data, "price")
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["skipped"], 2)
        self.assertEqual(result["total"], Decimal("40.00"))
        self.assertEqual(result["average"], Decimal("13.33"))
        self.assertEqual(result["min"], Decimal("9.50"))
        self.assertEqual(result["max"], Decimal("20.00"))

    def test_csv_summary_missing_column(self):
        with self.assertRaises(ValueError):
            csv_mod.summarize_csv_column("a,b\n1,2\n", "price")

    def test_csv_summary_no_valid_numbers(self):
        with self.assertRaises(ValueError):
            csv_mod.summarize_csv_column("price\nn/a\n\n", "price")

    def test_invoice_calculation_with_discount_and_tax(self):
        items = [
            {"name": "Book", "qty": 2, "unit_price": "25.00"},
            {"name": "Lab", "qty": 1, "unit_price": "100.00"},
        ]
        res = inv_mod.calculate_invoice(items, discount_rate="0.10", tax_rate="0.15")
        self.assertEqual(res["subtotal"], Decimal("150.00"))
        self.assertEqual(res["discount"], Decimal("15.00"))
        self.assertEqual(res["tax"], Decimal("20.25"))
        self.assertEqual(res["total"], Decimal("155.25"))

    def test_invoice_validation_errors(self):
        with self.assertRaises(ValueError):
            inv_mod.calculate_invoice([])
        with self.assertRaises(ValueError):
            inv_mod.calculate_invoice([{"name": "X", "qty": 0, "unit_price": "10"}])
        with self.assertRaises(ValueError):
            inv_mod.calculate_invoice([{"name": "X", "qty": 1, "unit_price": "10"}], tax_rate="1.5")


    def test_csv_summary_skips_nan_and_infinity(self):
        data = "item,price\nA,10.00\nB,NaN\nC,Infinity\nD,-Infinity\nE,20.00\n"
        result = csv_mod.summarize_csv_column(data, "price")
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["skipped"], 3)
        self.assertEqual(result["total"], Decimal("30.00"))
        self.assertEqual(result["average"], Decimal("15.00"))

    def test_invoice_rejects_nan_infinity_and_bad_text(self):
        for bad in ("NaN", "Infinity", "-Infinity", "abc"):
            with self.assertRaises(ValueError):
                inv_mod.calculate_invoice([{"name": "X", "qty": 1, "unit_price": bad}])
            with self.assertRaises(ValueError):
                inv_mod.calculate_invoice([{"name": "X", "qty": bad, "unit_price": "10"}])
        with self.assertRaises(ValueError):
            inv_mod.calculate_invoice([{"name": "X", "qty": 1, "unit_price": "10"}], discount_rate="NaN")
        with self.assertRaises(ValueError):
            inv_mod.calculate_invoice([{"name": "X", "qty": 1, "unit_price": "10"}], tax_rate="Infinity")


if __name__ == "__main__":
    unittest.main()
