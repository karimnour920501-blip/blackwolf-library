"""Calculate a remaining budget using decimal arithmetic."""
from decimal import Decimal

def remaining(income, expenses):
    income = Decimal(str(income))
    values = [Decimal(str(x)) for x in expenses]
    if any(not x.is_finite() or x < 0 for x in [income, *values]):
        raise ValueError("Amounts must be finite and nonnegative")
    return income - sum(values, Decimal(0))

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("income")
    p.add_argument("expenses", nargs="*")
    a = p.parse_args()
    print(remaining(a.income, a.expenses))
