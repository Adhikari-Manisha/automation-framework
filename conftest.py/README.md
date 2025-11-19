# README.md

## Overview
Hybrid automation framework covering:
- UI: Selenium end-to-end with page objects, custom waits, retry logic, screenshots, logging.
- API: jsonplaceholder GET/POST with positive/negative tests.
- DB: SQLite validations and API-to-DB integration checks.
- Data-driven: JSON & CSV inputs.
- Parallel & reporting: pytest-xdist and pytest-html.

## Setup
1. Python 3.10+
2. `pip install -r requirements.txt`
3. Ensure Chrome is installed; chromedriver is managed by Selenium 4 (no separate binary needed).

## Run
- Full parallel suite with HTML report:
  `pytest -n 4 --html=report.html --self-contained-html -q`

- Single test:
  `pytest tests/test_e2e_purchase.py -q`

- Environment overrides (optional):
  `BASE_URL=https://www.saucedemo.com HEADLESS=false pytest -n 4 --html=report.html --self-contained-html`

## CI (GitHub Actions)
```yaml
name: automation
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.10"
      - run: pip install -r automation_framework/requirements.txt
      - run: |
          export BASE_URL=https://www.saucedemo.com
          pytest -n 4 --html=report.html --self-contained-html -q
      - uses: actions/upload-artifact@v4
        with:
          name: html-report
          path: report.html
