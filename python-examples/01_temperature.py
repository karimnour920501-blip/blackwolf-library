"""Convert Celsius to Fahrenheit and back; Python 3 standard library."""
def c_to_f(c):
    return c * 9 / 5 + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("value", type=float)
    p.add_argument("--from-unit", choices=["C", "F"], default="C")
    a = p.parse_args()
    print(c_to_f(a.value) if a.from_unit == "C" else f_to_c(a.value))
