# Day 7 — Python Dev Environment Setup

**IIT Gandhinagar | PG Diploma in AI-ML & Agentic AI Engineering**  
Day 7 AM · Take-Home Assignment

---

## What This Does

An automated developer onboarding script that validates a Python environment before a new hire starts working. Runs 8 checks and generates a `setup_report.txt` with PASS/FAIL results.

### Checks Performed
| Check | What It Verifies |
|---|---|
| Python Version | Must be 3.10 or above |
| Virtual Environment | Must be running inside a venv |
| Internet Connectivity | Hits google.com with a timeout |
| Disk Space | Warns if free space is below 1GB |
| numpy | Installed and version logged |
| requests | Installed and version logged |
| pylint | Installed and version logged |
| black | Installed and version logged |

---

## Setup & Usage

```bash
# 1. Create and activate virtual environment
python -m venv onboarding_env
source onboarding_env/bin/activate      # Mac/Linux
onboarding_env\Scripts\activate         # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the script
python onboard.py

# Run with verbose output (shows timing per check)
python onboard.py --verbose

# Run with auto-fix (installs missing packages automatically)
python onboard.py --fix
```

---

## Sample Output

```
=== Developer Onboarding Check ===

[PASS] Python version: 3.11.4 (>= 3.10 required)
[PASS] Virtual environment: Active (onboarding_env)
[PASS] Internet connectivity: OK
[PASS] Disk space: 45.23 GB free
[PASS] numpy installed: version 1.26.4
[PASS] requests installed: version 2.31.0
[PASS] pylint installed: version 3.0.3
[PASS] black installed: version 24.3.0

---
Result: 8/8 checks passed ✓
Total execution time: 1.243s

Report saved to: setup_report.txt
```

---

## Code Quality

- **Pylint score:** ≥ 8/10 (run `pylint onboard.py --rcfile=.pylintrc`)
- **Formatted with:** Black (`black onboard.py`)

---

## Project Structure

```
day7-python-dev-setup/
├── onboard.py          # Main onboarding script (Part A + B)
├── setup_report.txt    # Generated report after running the script
├── requirements.txt    # Pinned dependencies
├── .pylintrc           # Pylint config tuned for beginner AI/ML projects
├── .gitignore          # Excludes venv and cache files
└── README.md           # This file
```

---

## Part C — Interview Answers

### Q1: What is a Python virtual environment?

A virtual environment is an isolated Python installation that lives inside your project folder. Think of it like a separate apartment — each project gets its own apartment with its own furniture (packages), so they don't interfere with each other. Without it, all your projects share the same Python installation, and installing a new package for one project can break another that depends on a different version.

### Q2: The 5 issues in the provided code

```python
# ORIGINAL — 5 issues
import os, sys, json          # Issue 1: multiple imports on one line
def checkVersion():            # Issue 2: not snake_case (should be check_version)
    v = sys.version_info
    if v.major >= 3 and v.minor>=11:   # Issue 3: missing space around >= operator
        return "Good"
    else:
        return "Bad"
result = checkVersion()
temp = 42                      # Issue 4: unused variable
print( "Version status:" , result )    # Issue 5: unnecessary spaces inside parens
```

**Fixed version:**
```python
"""Version checker module."""
import sys


def check_version():
    """Check if Python version meets the minimum requirement."""
    v = sys.version_info
    if v.major >= 3 and v.minor >= 11:
        return "Good"
    return "Bad"


result = check_version()
print("Version status:", result)
```

### Q3: Three causes for ModuleNotFoundError on numpy

| Cause | Diagnostic Command |
|---|---|
| Installed in system Python, not in active venv | `which python` / `where python` |
| Package installed for a different Python version | `pip show numpy` |
| Virtual environment not activated | `python -c "import sys; print(sys.prefix)"` |

---

## Part D — AI Usage Evaluation

The `.pylintrc` in this repo was generated with the following prompt:

> *"Generate a .pylintrc configuration file tailored for a beginner-friendly AI/ML Python project. It should be lenient enough not to discourage beginners, but strict enough to enforce docstrings, snake_case naming, and reasonable function complexity. Include comments explaining each section."*

**Evaluation:** The AI correctly identified that ML code needs longer line lengths (100 vs the default 79), and that short variable names like `x`, `y`, `df` are standard in data science. It also correctly disabled `R0903` (too-few-public-methods), which triggers excessively on simple ML data classes. However, it initially disabled `C0116` (missing-function-docstring) which was too lenient — beginners should be required to write docstrings as it builds good habits. I re-enabled that check. The `ignored-modules` section for numpy and torch was a valuable addition I wouldn't have thought to include manually, as Pylint often raises false errors on these libraries.
