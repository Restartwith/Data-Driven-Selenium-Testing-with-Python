from __future__ import annotations

import re
from pathlib import Path


def ensure_report_dir(path: str | Path) -> Path:
    report_dir = Path(path)
    report_dir.mkdir(parents=True, exist_ok=True)
    return report_dir


def build_screenshot_path(test_name: str, output_dir: str | Path) -> Path:
    safe_name = re.sub(r"[^A-Za-z0-9]+", "_", test_name).strip("_") or "screenshot"
    screenshot_dir = ensure_report_dir(output_dir)
    return screenshot_dir / f"{safe_name}.png"


def append_test_report(path: str | Path, test_name: str, status: str, screenshot_path: str | Path | None = None) -> Path:
    report_path = Path(path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with report_path.open("a", encoding="utf-8") as handle:
        screenshot_value = str(screenshot_path) if screenshot_path is not None else "None"
        handle.write(f"{test_name} | {status} | {screenshot_value}\n")
    return report_path
