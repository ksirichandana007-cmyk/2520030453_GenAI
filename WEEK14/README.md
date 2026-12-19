# WEEK14 – HR RAG Experiment

This is an individual, standalone WEEK14 package. Keep the `common` folder beside the `WEEK14` folder.

## Setup (Windows PowerShell)

Open the terminal in the extracted `WEEK14` package folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r common\requirements.txt
```

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

Copy `common\.env.example` to `common\.env` and edit the settings as needed. Do not share API keys.

## Run WEEK14

```powershell
py WEEK14\ingest.py
py WEEK14\explore_mongo.py
```
MongoDB must be running and configured. This experiment ingests the PDFs in `common/documents`.
