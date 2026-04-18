# QA Automation (Selenium) with CI/CD

A minimal QA automation project demonstrating how to run a **headless Selenium UI test** in **GitHub Actions** on every push.

## What this project does

- Opens `google.com`
- Searches for **"Selenium Python"**
- Verifies search results are displayed

The test is intentionally small and stable:
- Uses explicit waits (no brittle sleeps)
- Runs headless for CI
- Attempts to handle Google's consent dialog when it appears

## Project structure

```
qa-cicd-project/
  .github/workflows/qa-tests.yml   # CI pipeline
  tests/test_google_search.py      # Selenium test
  requirements.txt                # Python dependencies
```

## Requirements

- Python 3.11+
- Google Chrome installed (for local runs)

## Local setup

From the `qa-cicd-project/` directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the test locally

From the `qa-cicd-project/` directory:

```bash
python -m unittest discover -s tests -v
```

## CI/CD (GitHub Actions)

The workflow lives at:
- `.github/workflows/qa-tests.yml`

It runs automatically on:
- Every `push`

Pipeline steps:
- Checks out the repository
- Sets up Python 3.11
- Installs Google Chrome
- Installs Python dependencies
- Runs `python -m unittest discover -s tests -v`

## Notes & troubleshooting

- **ChromeDriver management**: the test uses `webdriver-manager` to download a compatible ChromeDriver at runtime.
- **Headless stability**: CI runs use `--headless=new`, `--no-sandbox`, and `--disable-dev-shm-usage` for reliability.
- **Consent dialog**: depending on region, Google may display a consent screen; the test attempts common "Accept" buttons and continues if not shown.

