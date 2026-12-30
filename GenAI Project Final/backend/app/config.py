import os
from pathlib import Path
from dotenv import load_dotenv
ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT.parent / ".env")
def env(k, d=""): return os.getenv(k, d)
