# Grade Calculator with CI/CD

FastAPI backend, HTML/CSS/JS frontend, pytest tests and a GitHub Actions pipeline.

![CI](https://github.com/sumairanooruddin786-droid/cicd-grade-calculator/actions/workflows/ci.yml/badge.svg)

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open http://127.0.0.1:8000

## Test
    pytest -v

## Pipeline
Every push and pull request runs: checkout, Python 3.12 setup, install, tests.

## Failure simulation
1. In `app/grades.py`, change `(80, "A+")` to `(85, "A+")` and push: the pipeline fails.
2. Change it back to 80 and push: the pipeline passes.
