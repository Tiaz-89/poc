import csv
from pathlib import Path

from src.loader.parse import load_rows, transform_row, SCHEMA_COLUMNS


def test_transform_row_projects_schema(tmp_path: Path):
    csv_path = tmp_path / "rows.csv"
    csv_path.write_text(
        "id,name,email,extra\n1,Alice,alice@example.com,ignored\n",
        encoding="utf-8",
    )

    rows = load_rows(str(csv_path))
    transformed = transform_row(rows[0])

    assert set(transformed.keys()) == set(SCHEMA_COLUMNS)
    assert transformed["name"] == "Alice"
    assert transformed["status"] == ""
