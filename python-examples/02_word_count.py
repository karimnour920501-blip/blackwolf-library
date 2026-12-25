"""Count words in Unicode text without external dependencies."""
from collections import Counter

def count_words(text):
    return Counter(text.casefold().split())

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("text")
    a = p.parse_args()
    for word, count in count_words(a.text).most_common():
        print(f"{word}: {count}")
