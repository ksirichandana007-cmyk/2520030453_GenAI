# WEEK11 – LLM Sampling and Evaluation

## Contents
- `app.py` – interactive FastAPI demo for temperature, top-k, top-p and greedy decoding
- `evalkit.py` – model loading, generation and rule-based answer labels
- `golden.json` – evaluation questions
- `sweep.py` – run sampling settings across the golden question set
- `review.py` – summarize human-reviewed labels from `sweep_raw.csv`
- `static/index.html` – web interface

## Requirements
Use Python 3.10–3.12. The first run downloads `Qwen/Qwen2.5-0.5B-Instruct` from Hugging Face (internet required; roughly 1 GB).

## Run the interactive web demo (Windows PowerShell / VS Code)
From the `GenAI` folder:

```powershell
cd WEEK11
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py app.py
```

Wait until `Model ready.` and the server says it is running, then open `http://127.0.0.1:8000`. API docs: `http://127.0.0.1:8000/docs`. Keep the terminal open while using the site; press Ctrl+C to stop.

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

## Run the sampling experiment (optional, separate terminal after installing requirements)
```powershell
py sweep.py --quick
```
This runs a smaller test. To run the full sweep, use `py sweep.py`. It writes `sweep_raw.csv`, `sweep_summary.csv`, and `pass_rate.png`.

After editing the `reviewed_label` column in `sweep_raw.csv`, run:
```powershell
py review.py
```

## Notes
- First model download can take several minutes.
- If port 8000 is already in use, stop the other server with Ctrl+C before starting this one.
- The labels are heuristic/rule-based evaluation labels, not a full semantic or factuality assessment.
