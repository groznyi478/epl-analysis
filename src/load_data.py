import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PATH = ROOT / "data" / "source.csv"


def load_rows(path=DEFAULT_PATH):
    with open(path, encoding="latin-1", newline="") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    rows = load_rows()
    print(len(rows))
    print(rows[0])