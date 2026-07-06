from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any, Dict, List


def _resolve_path(file_path: str | Path) -> Path:
    path = Path(file_path)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent.parent / path


def load_csv_data(file_path: str | Path) -> List[Dict[str, str]]:
    with _resolve_path(file_path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_json_data(file_path: str | Path) -> List[Dict[str, Any]]:
    with _resolve_path(file_path).open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    if isinstance(data, list):
        return data
    return [data]
