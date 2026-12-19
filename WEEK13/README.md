# WEEK13 — Embeddings Lab: TF-IDF vs BM25 vs Sentence-Transformers

This experiment compares three retrieval methods over 15 DSA notes:

- **TF-IDF** — keyword-based vector similarity.
- **BM25** — keyword-based ranking with term-frequency weighting.
- **Dense embeddings** — multilingual sentence-transformer similarity.

The test set contains 15 questions, including keyword, paraphrase, and multilingual examples.

## Files

| File | Purpose |
|---|---|
| `corpus.json` | The 15 DSA notes used for retrieval. |
| `queries.json` | The 15 test questions and expected note IDs. |
| `compare.py` | Runs all three retrieval methods and prints the results and correct-answer totals. |
| `requirements.txt` | Python dependencies. |

## Run on Windows with VS Code

Open the terminal at the `GenAI` folder, then run these commands one at a time:

```powershell
cd WEEK13
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py compare.py
```

If PowerShell blocks activation, run this once in the same terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## First run

The first run downloads `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` from Hugging Face (approximately 470 MB). Keep the internet connection on. Later runs normally use the cached model.

## Expected output

The terminal prints each question, the best matching note from TF-IDF, BM25, and Dense retrieval, and whether each result matches the expected note. It then prints the number of correct answers for each method.

Keep `corpus.json` and `queries.json` in the same folder as `compare.py` when running the script.
