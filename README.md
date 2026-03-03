# Day 7 — Python Dev Environment Setup

IIT Gandhinagar | PG Diploma AI-ML & Agentic AI Engineering

## What This Does
Automated onboarding script that validates a new developer's Python setup.
Checks Python version, virtual environment, installed tools, and internet connectivity.
Generates a pass/fail report saved to `setup_report.txt`.

## How to Run
```bash
# Create and activate virtual environment
python -m venv onboarding_env
source onboarding_env/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run the script
python onboard.py
```

## Tools Used
- Python 3.11
- pylint, black, numpy, requests
