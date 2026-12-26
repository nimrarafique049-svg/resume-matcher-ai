# Resume Matcher AI

An AI-based Resume Matcher project that aims to match candidate profiles with suitable job opportunities based on skills and experience.

## Project Overview

This project generates synthetic candidate profiles, job postings, and application outcomes for developing and testing a resume matching system.

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd resume-matcher-ai
```

### 2. Create and activate virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Generate Synthetic Data

Run:

```bash
python src/matcher/data_gen.py
```

The generator creates:

- 300 synthetic candidates
- 60 job postings
- 1,200 application outcomes

Generated files are saved in `data/synthetic/`.

## Run Tests

```bash
python -m pytest -v
```

## Technologies Used

- Python 3.12
- FastAPI
- Pydantic
- Scikit-learn
- Pytest

## Note

This project currently uses synthetic data for development and testing purposes.