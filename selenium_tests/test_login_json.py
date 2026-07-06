import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from utils.data_loader import load_json_data
from utils.reporting import append_test_report, build_screenshot_path, ensure_report_dir


@pytest.mark.skipif(os.getenv("RUN_SELENIUM") != "1", reason="Set RUN_SELENIUM=1 to run live browser tests")
@pytest.mark.parametrize("row", load_json_data(Path("data/test_data.json")))
def test_login_with_json_data(row):
    report_dir = ensure_report_dir(Path("reports") / "selenium")
    report_path = report_dir / "test_report.txt"
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.saucedemo.com")
        driver.find_element(By.ID, "user-name").send_keys(row["username"])
        driver.find_element(By.ID, "password").send_keys(row["password"])
        driver.find_element(By.ID, "login-button").click()
        assert row["expected_result"] in driver.page_source.lower()
        append_test_report(report_path, f"json_login_{row['username']}", "passed")
    except Exception:
        screenshot_path = build_screenshot_path(f"json_login_{row['username']}", report_dir)
        driver.save_screenshot(str(screenshot_path))
        append_test_report(report_path, f"json_login_{row['username']}", "failed", screenshot_path)
        raise
    finally:
        driver.quit()
