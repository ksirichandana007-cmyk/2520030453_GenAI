# WEEK9 – Transformer Attention Visualization

This practical extracts attention weights from two pretrained Transformer models and visualizes them as heatmaps:

- **BERT (`bert-base-uncased`)** – encoder-only, bidirectional attention.
- **GPT-2 (`gpt2`)** – decoder-only, causal attention.

## Files

- `visualization_attention.py` – loads both models, extracts attention weights, prints tensor shapes, and creates two visualizations.
- `requirements.txt` – Python dependencies.

## Prerequisites

- Python 3.10 or newer recommended.
- Internet connection for the first run. Hugging Face downloads the BERT and GPT-2 model files the first time.
- Enough disk space and memory for PyTorch and both models.

## Run in VS Code on Windows PowerShell

Open the `GenAI` folder in VS Code, open a terminal, and run:

```powershell
cd WEEK9
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py visualization_attention.py
```

If PowerShell blocks virtual-environment activation, run this in the same terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Expected output

The script downloads/loads the two models, prints the number of layers and attention tensor shapes, then opens two Matplotlib figures:

1. `bert_vs_gpt2_attention.png` – BERT and GPT-2 attention heatmaps side by side (Layer 6, Head 4).
2. `bert_multihead_grid.png` – four BERT attention heads from Layer 1.

Both PNG files are also saved in the `WEEK9` folder. Close each plot window to let the script continue to the next one.

## Notes

- The first run can take several minutes because the model weights must be downloaded.
- Keep the terminal open while the script runs.
- The script requests `attn_implementation="eager"` so Transformers returns attention weights.
- If you see a NumPy initialization warning from PyTorch, check that NumPy installed successfully with `py -m pip show numpy`. You can reinstall it with `py -m pip install --upgrade numpy`.
