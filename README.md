## Bigram Text Generator

A tiny bigram-based word generator that learns word-to-word transitions from a text corpus and then streams a random sequence of words.

It builds a successor dictionary from the corpus (stripping common punctuation and lowercasing), then asks you for a starting word and prints 100 following words by repeatedly sampling a random successor. If the current word has no successors, it backs off to a random word seen in the corpus.

### Files
- `main.py` — the generator script
- `corpus_large.txt` — default training corpus (used by the script)
- `corpus_small.txt` — smaller sample corpus
- `pyproject.toml`, `uv.lock` — present for UV usage; no third-party deps required

## Prerequisites
- Python 3.8+ (no external packages required)
- Optional: [UV](https://docs.astral.sh/uv/) for running via `uv run`

## Run it (Windows PowerShell)

### Option 1: Using UV
```powershell
uv run .\main.py
```

### Option 2: Using plain Python
```powershell
python .\main.py
```

You will be prompted:
```
Enter a word:
```
Type any word (ideally one that appears in the corpus). The script will then print words with a small random delay to mimic streaming.

## How it works
1. Reads `corpus_large.txt` line by line.
2. Splits on whitespace, strips punctuation `.;,-“’”:?—‘!()_`, lowercases.
3. Builds a mapping `{word -> [list of successors]}` from consecutive word pairs.
4. Starts from your input word and samples 100 next words:
	- If the word has no entry in the mapping, it backs off to a random known word.

## Customization
- Use the small corpus: open `main.py` and change the first line that opens the file to `corpus_small.txt`.
- Change output length: in `main.py`, adjust `for _ in range(100):` to your desired number.
- Tweak punctuation stripping: modify the characters inside `strip(".;,-“’”:?—‘!()_")`.
- Make it deterministic: add `random.seed(123)` near the top to get repeatable output.

## Notes & Tips
- If your starting word isn’t found, the script automatically picks a random word from the corpus.
- Ensure the corpus files are UTF-8 encoded (they are by default here).
- Very short corpora may lead to repetitive or sparse outputs—use `corpus_large.txt` for better variety.

## Example session
```
PS D:\...\Bigram> uv run .\main.py
Enter a word: time
the world is ...
```

