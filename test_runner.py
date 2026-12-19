"""Run all saved input/expected test pairs. Run: python test_runner.py"""
import json
from pathlib import Path
from main import analyze_text

INPUT_DIR = Path("tests/input")
EXPECTED_DIR = Path("tests/expected")


def load_test_input(path):
    return path.read_text(encoding="utf-8")


def load_expected_output(path):
    return json.loads(path.read_text(encoding="utf-8"))


def get_test_files():
    return sorted(INPUT_DIR.glob("*.txt"))


def compare_results(actual, expected):
    return actual == expected


def run_single_test(input_path):
    expected_path = EXPECTED_DIR / (input_path.stem + ".json")
    text = load_test_input(input_path)
    expected = load_expected_output(expected_path)
    actual = analyze_text(text)
    return compare_results(actual, expected), actual, expected


def run_all_tests():
    passed = 0
    failed = 0
    for input_path in get_test_files():
        ok, actual, expected = run_single_test(input_path)
        if ok:
            print(f"PASS: {input_path.name}")
            passed += 1
        else:
            print(f"FAIL: {input_path.name}")
            print("Expected:", expected)
            print("Actual:  ", actual)
            failed += 1
    print(f"\nResult: {passed} passed, {failed} failed, {passed + failed} total.")
    return failed == 0


def main():
    success = run_all_tests()
    raise SystemExit(0 if success else 1)


if __name__ == "__main__":
    main()
