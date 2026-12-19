# Text Analyzer

## Author
Abdusaminov Nurmukhammad AI 25-9

## Presentation and video
- Presentation: https://docs.google.com/presentation/d/1HcjW1QfR1DqBs7bm-ZykZDzaZLiB6PNv/edit?usp=sharing&ouid=116441132648431382812&rtpof=true&sd=true
- Video: https://drive.google.com/file/d/1TkBPfNA8FI5p2xEBkx_3T_h2udUQNpmj/view?usp=sharing

A Python project that reads text from a file, analyzes it, and saves a report.

## Overview
Text Analyzer helps users understand the contents of a text. It counts words, characters, letters, digits, and sentences; measures vowels and consonants; finds the longest and shortest words; and shows word frequency.

## Features
- Reads UTF-8 text from `input.txt`.
- Counts words and characters (with and without spaces).
- Counts letters, digits, sentences, vowels, and consonants.
- Finds the longest and shortest words.
- Calculates case-insensitive word frequency.
- Saves a readable report to `output.txt`.
- Includes 12 automated test cases with separate input and expected-output files.

## Project structure
```text
Text_Analyzer_Project/
├── main.py
├── input.txt
├── output.txt
├── test_runner.py
├── tests/
│   ├── input/
│   └── expected/
├── docs/
│   └── video_script.md
└── README.md
```

## Requirements
- Python 3.9 or newer
- No third-party Python packages are required.

## How to run
1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:
   ```bash
   python main.py
   ```
4. Edit `input.txt` to analyze your own text.
5. Run `python main.py` again. The updated report will be saved in `output.txt`.

## How to run tests
```bash
python test_runner.py
```
The test runner compares the program's actual results with the expected JSON files. It returns a non-zero exit code if a test fails.

## Functions and algorithms
The project uses small functions so each task is easy to understand and test:
- `read_file()` — reads UTF-8 text.
- `extract_words()` — uses a regular expression to separate words from punctuation.
- `count_words()` — counts extracted words.
- `count_characters()` — counts every character, including spaces.
- `count_characters_without_spaces()` — ignores whitespace.
- `count_letters()` — counts English and Russian letters.
- `count_digits()` — counts numeric characters.
- `count_sentences()` — counts sentence-ending punctuation.
- `count_vowels()` and `count_consonants()` — classify letters.
- `find_longest_word()` and `find_shortest_word()` — use `max()` and `min()` with word length.
- `word_frequency()` — uses `Counter` and `casefold()` to count words without case differences.
- `save_report()` — writes a formatted report to a file.
- `analyze_text()` — combines results into a dictionary.

## Testing
There are 12 test cases in `tests/input/` and matching expected results in `tests/expected/`. They cover normal text, empty input, one word, digits, punctuation, repeated words, capitalization, multiple sentences, extra spaces, Russian text, and mixed content.

## Design decisions
- UTF-8 is used so English and Russian text can be read.
- Punctuation is excluded from word tokens but included in the total character count.
- Word-frequency matching is case-insensitive.
- Empty text is handled safely; longest/shortest word return `N/A`.

## Challenges
Potential challenges include defining what counts as a word, handling punctuation, supporting different alphabets, and correctly handling empty files. Regular expressions, Unicode-aware string methods, and separate functions help address these issues.

## Possible improvements
- Add a graphical user interface.
- Support more languages and custom vowel rules.
- Export reports to CSV or HTML.
- Add readability and keyword statistics.

## Screenshots
Add screenshots after running the program:
1. Terminal showing `python main.py`.
2. `output.txt` containing the report.
3. Terminal showing the test results.

## Presentation and video
- Presentation: add your public presentation link here after uploading the slides.
- Video: add your video link here after recording and uploading it.




