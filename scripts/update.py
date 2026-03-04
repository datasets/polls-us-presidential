import csv
import sys
from pathlib import Path

import requests


SOURCE_URL = (
    "https://projects.fivethirtyeight.com/trump-approval-data/approval_polllist.csv"
)
OUTPUT_FILE = "approval_polllist.csv"


def read_header(path: Path):
    with path.open(newline="", encoding="utf-8") as fh:
        return next(csv.reader(fh))


def main():
    repo_root = Path(__file__).resolve().parents[1]
    output = repo_root / OUTPUT_FILE
    temp = repo_root / f".{OUTPUT_FILE}.tmp"

    response = requests.get(SOURCE_URL, timeout=60)
    response.raise_for_status()
    content_type = response.headers.get("content-type", "").lower()
    if "text/csv" not in content_type and not response.text.lstrip().startswith(
        "president,"
    ):
        print(
            "Source returned non-CSV content; skipping update to avoid corrupt output"
        )
        return

    if not response.text.strip():
        raise RuntimeError("Fetched empty CSV from source")

    temp.write_text(response.text, encoding="utf-8")

    if output.exists() and read_header(output) != read_header(temp):
        print(
            "Schema mismatch detected in approval_polllist.csv; keeping existing file"
        )
        temp.unlink(missing_ok=True)
        return

    temp.replace(output)
    print("Updated approval_polllist.csv")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Updater error: {exc}")
        sys.exit(1)
