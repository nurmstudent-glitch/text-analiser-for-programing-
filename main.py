"""
Text Analyzer
A beginner-friendly text analysis project using Python functions and file handling.
Run: python main.py
"""

import re
from collections import Counter
from pathlib import Path

VOWELS = set("aeiouаеёиоуыэюяAEIOUАЕЁИОУЫЭЮЯ")
LETTERS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
              "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
              "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ")


def read_file(filename):
    """Read UTF-8 text from a file. Return an empty string if it is empty."""
    return Path(filename).read_text(encoding="utf-8")


def extract_words(text):
    """Return words containing letters or digits; punctuation is ignored."""
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)?", text, flags=re.UNICODE)


def count_words(text):
    return len(extract_words(text))


def count_characters(text):
    """Count all characters, including spaces and punctuation."""
    return len(text)


def count_characters_without_spaces(text):
    return sum(1 for char in text if not char.isspace())


def count_letters(text):
    return sum(1 for char in text if char in LETTERS)


def count_digits(text):
    return sum(1 for char in text if char.isdigit())


def count_sentences(text):
    """Count sentence-ending punctuation marks followed by optional quotes/brackets."""
    endings = re.findall(r"[.!?]+(?=[\"'»”’)\]]*\s|[\"'»”’)\]]*$)", text)
    return len(endings)


def count_vowels(text):
    return sum(1 for char in text if char in VOWELS)


def count_consonants(text):
    return sum(1 for char in text if char in LETTERS and char not in VOWELS)


def find_longest_word(text):
    words = extract_words(text)
    return max(words, key=len) if words else "N/A"


def find_shortest_word(text):
    words = extract_words(text)
    return min(words, key=len) if words else "N/A"


def word_frequency(text):
    """Return word counts without distinguishing uppercase and lowercase."""
    words = [word.casefold() for word in extract_words(text)]
    return dict(sorted(Counter(words).items()))


def save_report(text, filename):
    """Analyze text and save a readable report."""
    frequencies = word_frequency(text)
    most_common = Counter(frequencies).most_common(1)
    common_text = f"{most_common[0][0]} ({most_common[0][1]})" if most_common else "N/A"

    lines = [
        "TEXT ANALYZER REPORT",
        "=" * 24,
        f"Words: {count_words(text)}",
        f"Characters (with spaces): {count_characters(text)}",
        f"Characters (without spaces): {count_characters_without_spaces(text)}",
        f"Letters: {count_letters(text)}",
        f"Digits: {count_digits(text)}",
        f"Sentences: {count_sentences(text)}",
        f"Vowels: {count_vowels(text)}",
        f"Consonants: {count_consonants(text)}",
        f"Longest word: {find_longest_word(text)}",
        f"Shortest word: {find_shortest_word(text)}",
        f"Most frequent word: {common_text}",
        "",
        "WORD FREQUENCY:",
    ]
    if frequencies:
        lines.extend(f"{word}: {amount}" for word, amount in frequencies.items())
    else:
        lines.append("No words found.")
    Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return "\n".join(lines)


def analyze_text(text):
    """Return all analysis values in a dictionary."""
    frequencies = word_frequency(text)
    most_common = Counter(frequencies).most_common(1)
    return {
        "words": count_words(text),
        "characters": count_characters(text),
        "characters_without_spaces": count_characters_without_spaces(text),
        "letters": count_letters(text),
        "digits": count_digits(text),
        "sentences": count_sentences(text),
        "vowels": count_vowels(text),
        "consonants": count_consonants(text),
        "longest_word": find_longest_word(text),
        "shortest_word": find_shortest_word(text),
        "word_frequency": frequencies,
        "most_frequent_word": most_common[0][0] if most_common else "N/A",
    }


def main():
    input_path = Path("input.txt")
    output_path = Path("output.txt")

    if not input_path.exists():
        input_path.write_text(
            "Python is useful. Python makes text analysis easier!",
            encoding="utf-8"
        )
        print("Created input.txt with sample text.")

    text = read_file(input_path)
    report = save_report(text, output_path)

    print("\n" + report)
    print(f"\nReport saved to: {output_path.resolve()}")


if __name__ == "__main__":
    main()
