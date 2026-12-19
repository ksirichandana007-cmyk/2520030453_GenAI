# WEEK10 – Transformer Architecture Comparison (Web Experiment)

This experiment compares three Transformer model families through a local web app:
- **BERT** (encoder): predicts masked tokens.
- **DistilGPT-2** (decoder): continues text autoregressively.
- **Flan-T5** (encoder–decoder): follows text instructions / answers questions.

## Requirements
- Python 3.10–3.12 recommended
- Internet connection for the first run (downloads model files from Hugging Face)
- Several GB of free disk space recommended for model downloads and caches

## Run in VS Code on Windows PowerShell
Open the `WEEK10` folder in VS Code, then run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py app.py
```

If PowerShell blocks activation, run this in the same terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

When the terminal prints `Models ready.` and the server is running, open:

- http://127.0.0.1:8000 – interactive comparison page
- http://127.0.0.1:8000/docs – API documentation
- http://127.0.0.1:8000/golden – mini golden-set evaluation endpoint

Keep the terminal/server running while using the browser. The first startup can take several minutes because all three models are downloaded and loaded. Stop the server with `Ctrl+C`.

## Example inputs
- BERT sentence: `A stack follows [MASK] order.`
- Question for GPT-2 and Flan-T5: `Which data structure uses LIFO order?`
- Optional context: `A stack follows LIFO order. A queue follows FIFO order.`

The app runs locally; model inference happens on your machine. The `/golden` endpoint evaluates five built-in DSA questions with a simple first-answer match, so treat its score as a small demonstration rather than a comprehensive model benchmark.
