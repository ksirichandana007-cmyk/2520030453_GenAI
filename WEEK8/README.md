# WEEK8 – Module II Interactive Attention Lab

## Files
- `main.py`: Interactive 4x4 matrix self-attention demonstration.
- `requirements.txt`: PyTorch dependency.

## Run in VS Code (Windows PowerShell)
Open the `WEEK8` folder in VS Code, then run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py main.py
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Use
- Enter a short prompt (or press Enter for the default).
- Enter number of attention heads: `1`, `2`, or `4` (Enter defaults to `2`).
- Enable causal mask: `y` or `n` (Enter defaults to `y`).
- Enter `exit` to quit.

The program displays the input embedding matrix, projection matrices, Q/K/V,
raw scores, scaled/masked scores, softmax weights, per-head outputs,
concatenated heads, and final output projection.
