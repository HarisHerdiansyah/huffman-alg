# Huffman Compression

A Python implementation of [Huffman coding](https://en.wikipedia.org/wiki/Huffman_coding) — a lossless data compression algorithm that assigns shorter binary codes to more frequent characters and longer codes to less frequent ones.

The script compresses a UTF-8 text file, saves the result in both binary (`.bin`) and plain bitstring (`.txt`) formats, and prints a summary of file sizes, compression ratios, and per-step timing benchmarks.

---

## Project Structure

```
huffman-alg/
├── data/           # Input files to be compressed
├── huffman/        # Core library — Huffman algorithm source code
│   ├── __init__.py
│   └── processor.py
├── out/            # Output files produced by the script (.bin and .txt)
├── main.py         # Entry point — runs compression and prints the summary
├── pyproject.toml
└── README.md
```

| Directory / File | Responsibility |
|---|---|
| `data/` | Store input text files (`.txt`, `.csv`, `.json`, etc.) that you want to compress |
| `huffman/` | Self-contained Huffman library — build the tree, encode, decode, and save |
| `out/` | Compressed output files land here; gitignored by default |
| `main.py` | Glues everything together; prompts for input, runs compression, prints results |

> **Note:** The contents of `data/` and `out/` are gitignored. Add your own test files to `data/` locally.

---

## Requirements

- Python **3.13+**
- No third-party dependencies — the standard library is sufficient

---

## Setup

The project uses [`uv`](https://github.com/astral-sh/uv) for environment management.

```bash
# Install uv if you haven't already
pip install uv

# Create virtual environment and sync dependencies
uv sync
```

Alternatively, use a plain virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## Usage

```bash
python main.py
```

You will be prompted for two inputs:

```
File path: data/complaints.csv
Output filename (without extension): complaints_compressed
```

The script will:
1. Read the file as UTF-8 text
2. Fit the Huffman model (build frequency table and tree)
3. Transform the text into a bitstring
4. Save the compressed result to `out/<name>.bin` (true binary) and `out/<name>.txt` (plain bitstring)
5. Print a summary table

### Example Output

```
┌──────────────────────────────────────────┐
│          Huffman Compression Summary     │
├──────────────────────────────────────────┤
│  Original               94.8291 MB     │
│  Compressed (bin)        53.4412 MB     │
│  Compressed (txt)       427.5293 MB     │
├──────────────────────────────────────────┤
│  Ratio (bin)                 56.36 %    │
│  Ratio (txt)                450.83 %    │
├──────────────────────────────────────────┤
│  Fit time                    1.2341 s   │
│  Transform time              3.4512 s   │
│  Save to bin time            0.8823 s   │
│  Save to txt time            1.1034 s   │
└──────────────────────────────────────────┘
```

> **Tip:** The `.bin` output is the actual compressed file. The `.txt` output stores the raw bitstring (each bit as an ASCII `0`/`1` character) and is therefore much larger — useful for debugging or inspection.

---

## Output Formats

| Format | Description |
|---|---|
| `.bin` | True binary compressed file. First byte encodes padding length, followed by the packed bitstream. |
| `.txt` | Plain-text bitstring with padding info prepended as an 8-character binary header. |

---

## `HuffmanProcessor` API

The core logic lives in [`huffman/processor.py`](huffman/processor.py). You can use it directly as a library:

```python
from huffman import HuffmanProcessor

processor = HuffmanProcessor()

# Step-by-step
processor.fit(text)          # Build frequency table and Huffman tree
bitstring = processor.transform(text)  # Encode text to bitstring

# Or combined
bitstring = processor.fit_transform(text)

# Decode
original = processor.inverse_transform(bitstring)

# Save & load
processor.save_to_bin(bitstring, 'out/result.bin')
processor.save_to_txt(bitstring, 'out/result.txt')
loaded_bitstring = processor.load_bin('out/result.bin')
```

### Methods

| Method | Description |
|---|---|
| `fit(text)` | Builds the Huffman tree from the character frequencies in `text` |
| `transform(text)` | Encodes `text` into a bitstring using the fitted codes |
| `fit_transform(text)` | Shorthand for `fit()` then `transform()` |
| `inverse_transform(bitstring)` | Decodes a bitstring back to the original text |
| `save_to_bin(bitstring, path)` | Saves the bitstring as a packed binary file |
| `save_to_txt(bitstring, path)` | Saves the bitstring as a plain-text file |
| `load_bin(path)` | Loads a `.bin` file and returns the decoded bitstring |

### Public Attributes

| Attribute | Type | Description |
|---|---|---|
| `codes` | `dict[str, str]` | Mapping of each character to its Huffman binary code |

---

## Linting

The project uses [`ruff`](https://github.com/astral-sh/ruff) for linting and formatting:

```bash
uv run ruff check .
uv run ruff format .
```
