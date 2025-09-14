# Python BDD Automation Framework (starter)

This is a starter **Python + Behave + Selenium** automation framework scaffold tailored for a part-time developer.
It focuses on **Web + API** tests, CI integration, QASE reporting stub, and MS Teams notification.

## What's included
- `features/` — Behave feature files, steps and environment hooks.
- `pages/` — Simple Page Object example.
- `utils/` — QASE client stub, Teams notifier.
- `requirements.txt` — Python dependencies.
- `.github/workflows/ci.yml` — GitHub Actions workflow to run tests and send summary.
- `run_tests.sh` — Local runner script.
- `README` includes how to run locally and configure secrets.

## Quick start (local)
1. Create a Python 3.10+ venv:
```bash
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Set environment variables (replace placeholders):
```bash
export QASE_API_KEY="your_qase_api_key"
export QASE_PROJECT="PROJECT_CODE"
export TEAMS_WEBHOOK_URL="https://outlook.office.com/webhook/..."
export BASE_URL="https://example.com"
```

3. Run all tests:
```bash
bash run_tests.sh
# or: behave -f pretty
```

## CI (GitHub Actions)
The included workflow installs dependencies and runs `behave`. It expects secrets:
- `QASE_API_KEY`
- `TEAMS_WEBHOOK_URL`

## Notes & next steps
- This scaffold uses **webdriver-manager** for local ChromeDriver management.
- Appium / real devices are **not** included (can be added later).
- QASE integration is a minimal example that posts results; adapt to your Qase setup.
