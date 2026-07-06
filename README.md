# Data-Driven Selenium Testing with Python, Pytest, and CSV/JSON

This workspace contains a simple example of a data-driven testing framework built with:
- Selenium
- Python
- Pytest
- CSV and JSON test data

## Project structure

- `data/users.csv` - Sample CSV test data for login scenarios.
- `data/test_data.json` - Sample JSON test data for parameterized pytest cases.
- `utils/test_data_loader.py` - Utility functions to load CSV and JSON data.
- `selenium_tests/` - Selenium test examples that read datasets and execute login flows.
- `tests/` - Lightweight unit tests for the data-loading helpers.

## Setup

1. Create a Python virtual environment.
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the unit tests:
   ```bash
   pytest -q
   ```
4. Run the Selenium examples against a live browser (optional):
   ```bash
   set RUN_SELENIUM=1
   pytest -q selenium_tests
   ```

## Reports and screenshots

- When the Selenium tests run with `RUN_SELENIUM=1`, they write a plain-text report to the reports/selenium folder.
- If a test fails, a PNG screenshot is also saved there for easier debugging.
- The report includes the test name, status, and screenshot path when available.

## Notes

- The Selenium tests are written so they skip by default unless `RUN_SELENIUM=1` is set.
- For real browser execution, make sure ChromeDriver is available on your system.
