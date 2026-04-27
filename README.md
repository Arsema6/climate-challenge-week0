# climate-challenge-week0

Initial project setup for environment reproducibility and continuous integration.

## Prerequisites

- Python 3.11+
- pip

## Reproduce Environment

1. Create a virtual environment:
   - Windows (PowerShell):
     - `python -m venv .venv`
2. Activate the virtual environment:
   - Windows (PowerShell):
     - `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Verify Python is available:
   - `python --version`

## Project Layout

```text
.vscode/
.github/workflows/
src/
notebooks/
tests/
scripts/
.gitignore
requirements.txt
README.md
```

## CI

GitHub Actions workflow: `.github/workflows/ci.yml`

- Trigger: push to `main`
- Steps:
  - setup Python
  - print Python version
  - `pip install -r requirements.txt`

## Quick Check
- Run python --version and pip install -r requirements.txt to verify setup.
