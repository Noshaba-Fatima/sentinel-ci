# Sentinel-CI

[![Core CI Pipeline](https://github.com/Noshaba-Fatima/sentinel-ci/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Noshaba-Fatima/sentinel-ci/actions/workflows/ci.yml)

Lightweight Python prompt and payload sanitizer built to practice production GitHub Actions CI/CD workflows—featuring multi-job dependency graphs (`needs`), Ruff linting, Python 3.11 & 3.12 matrix testing, pip dependency caching, environment/secret injection, scheduled cron runs, and JUnit XML artifact uploads.

## Run Locally

```bash
pip install -r requirements.txt
ruff check .
python -m pytest -v