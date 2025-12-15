---
description: How to run code and install dependencies
---

Always follow these steps when running code or installing dependencies:

1.  **Environment**: Always use the virtual environment at `.venv`.
2.  **Python Version**: Ensure Python 3.12 is used.
3.  **Dependency Management**: Use `uv` for package installation.

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install uv
uv pip install -r requirements.txt
```

## Running Code

```bash
source .venv/bin/activate
python <script.py>
# OR
.venv/bin/python <script.py>
```
