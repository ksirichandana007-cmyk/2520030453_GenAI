# WEEK17 – HR RAG Experiment

This is an individual, standalone WEEK17 package. Keep the `common` folder beside the `WEEK17` folder.

## Setup (Windows PowerShell)

Open the terminal in the extracted `WEEK17` package folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r common\requirements.txt
```

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.

Copy `common\.env.example` to `common\.env` and edit the settings as needed. Do not share API keys.

## Run WEEK17

```powershell
py WEEK17\chatbot.py
```
Or start the web application:

```powershell
py WEEK17\app.py
```
Then open `http://127.0.0.1:8000`. Configure MongoDB and the required OpenAI API key in `common\.env` before use.
