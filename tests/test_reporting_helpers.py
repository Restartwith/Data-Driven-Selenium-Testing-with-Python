from pathlib import Path

from utils.reporting import append_test_report, build_screenshot_path, ensure_report_dir


def test_ensure_report_dir_creates_directory(tmp_path):
    report_dir = tmp_path / "artifacts" / "reports"

    created_dir = ensure_report_dir(report_dir)

    assert created_dir == report_dir
    assert created_dir.exists()


def test_build_screenshot_path_uses_safe_filename(tmp_path):
    screenshot_path = build_screenshot_path("Login failure: invalid user", tmp_path / "screens")

    assert screenshot_path.parent == tmp_path / "screens"
    assert screenshot_path.suffix == ".png"
    assert "Login_failure_invalid_user" in screenshot_path.name


def test_append_test_report_writes_entry(tmp_path):
    report_path = tmp_path / "reports" / "test_report.txt"

    written_path = append_test_report(report_path, "sample test", "failed", tmp_path / "sample.png")

    assert written_path == report_path
    content = report_path.read_text(encoding="utf-8")
    assert "sample test" in content
    assert "failed" in content
    assert "sample.png" in content
