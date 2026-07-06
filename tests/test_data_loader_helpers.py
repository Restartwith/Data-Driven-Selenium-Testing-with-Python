from pathlib import Path

from utils.data_loader import load_csv_data, load_json_data


def test_load_csv_data_returns_rows():
    rows = load_csv_data(Path("data/users.csv"))
    assert len(rows) == 2
    assert rows[0]["username"] == "standard_user"


def test_load_json_data_returns_items():
    rows = load_json_data(Path("data/test_data.json"))
    assert len(rows) == 2
    assert rows[1]["expected_result"] == "failure"
