# WEEK16 – HR RAG Experiment

This is an individual, standalone WEEK16 package. Keep the `common` folder beside the `WEEK16` folder.

## Setup (Windows PowerShell)

Open the terminal in the extracted `WEEK16` package folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r common\requirements.txt
```

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

Copy `common\.env.example` to `common\.env` and edit the settings as needed. Do not share API keys.

## Run WEEK16

```powershell
py WEEK16\evaluate.py
```
Run the earlier ingestion and indexing steps first so the retrieval evaluation has data to query.
