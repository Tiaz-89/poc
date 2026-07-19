"""CSV schema transform utilities (DL-204).

NOTE (data-loader #488): flake8 currently reports:
  src/loader/parse.py:14:80: E501 line too long (96 > 79 characters)
  src/loader/parse.py:31:1:  F401 'os' imported but unused
Both are reproduced below; see repro.md for the fix.
"""
import csv


SCHEMA_COLUMNS = [
  "id", "name", "email", "created_at", "updated_at", "status", "region"
  ]


def load_rows(path: str) -> list[dict]:
    """Load CSV rows from `path` and return them as a list of dicts."""
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return [row for row in reader]


def transform_row(row: dict) -> dict:
    """Project a raw CSV row down to the expected schema columns."""
    return {col: row.get(col, "") for col in SCHEMA_COLUMNS}
