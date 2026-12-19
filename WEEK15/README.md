# WEEK15 – HR RAG Experiment

This is an individual, standalone WEEK15 package. Keep the `common` folder beside the `WEEK15` folder.

## Setup (Windows PowerShell)

Open the terminal in the extracted `WEEK15` package folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r common\requirements.txt
```

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

Copy `common\.env.example` to `common\.env` and edit the settings as needed. Do not share API keys.

## Run WEEK15

```powershell
py WEEK15\index_chroma.py
py WEEK15\hnsw_tradeoff.py
```
Run the WEEK14 ingestion first if the source records are not already in MongoDB. The embedding model may download on first run.
