# Python Document Search Engine

A command-line document search engine implemented in Python for a university **Data Structures** course. It indexes local text documents using an **Inverted Index** for fast boolean keyword retrieval and extends core search with fuzzy matching, exact phrase search, and structured file (`.json` / `.csv`) querying.

## Features

- **Inverted Index Retrieval:** Cleans and tokenizes documents into a dictionary-based inverted index (`word -> documents`) for efficient lookup.
- **Boolean Query Operators:**
  - `word` — **AND** (document must contain the word).
  - `+word` — **OR** (document must contain at least one of the `+` words).
  - `-word` — **NOT** (excludes documents containing the word).
- **Input & Logic Validation:**
  - `Invalid Input` — rejects queries containing unsupported symbols.
  - `Logical Error` — detects duplicate or conflicting terms in the same query (e.g., `python -python`).
- **Advanced Search Modes:**
  - **Fuzzy Search (`advancea`):** Finds approximate word matches using `difflib.SequenceMatcher` (similarity ratio `> 0.7`) when an exact match is not present.
  - **Structured File Search (`advanceb`):** Parses and searches inside `.json` and `.csv` files.
  - **Sentence / Phrase Search (`advancec`):** Performs exact multi-word phrase matching across documents.
- **Complexity Analysis:** Includes a Big-O time complexity report in [`big-O-proj2.pdf`](./big-O-proj2.pdf).

## Architecture

- `TextCleaner` — strips punctuation/symbols while preserving alphanumeric tokens and whitespace.
- `InvertedIndex` — builds the word-to-document mapping from a target directory.
- `Search` — validates queries, parses boolean operators, and performs set operations (`&`, `|`, `-`) over indexed documents.
- `AdvancedSearch` — handles fuzzy matching (`advancea`), JSON/CSV parsing (`advanceb`), and phrase search (`advancec`).

## Usage

Requires **Python 3** (uses only standard library modules: `os`, `json`, `csv`, `difflib`).

1. Open `new.py` and update `folder_path` at the bottom of the file to point to your local folder containing the documents.
2. Run the script:

```bash
python new.py
```

3. Enter a query in the terminal.

### Query Examples

**Boolean Search** (contains `data`, optionally matches `python` or `java`, excludes `legacy`):

```text
data +python +java -legacy
```

**Fuzzy Search:**

```text
advancea algorthm
```

**JSON / CSV File Search:**

```text
advanceb search term
```

**Exact Sentence Search:**

```text
advancec inverted index
```
