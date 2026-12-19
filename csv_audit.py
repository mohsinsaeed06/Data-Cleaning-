"""Inspect CSV quality without modifying the dataset."""
import argparse
import csv
import json
from collections import Counter

MISSING = {"", "error", "unknown", "na", "n/a", "null", "nan"}


def audit_csv(path):
    """Count missing cells, duplicate rows and rows with an incorrect width."""
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        header = next(reader, None)
        if not header or any(not name.strip() for name in header):
            raise ValueError("CSV needs a nonempty header")
        if len(set(header)) != len(header):
            raise ValueError("CSV header contains duplicate names")

        missing = Counter({name: 0 for name in header})
        seen = set()
        rows = duplicates = malformed = 0
        for row in reader:
            rows += 1
            if len(row) != len(header):
                malformed += 1
                continue
            key = tuple(row)
            if key in seen:
                duplicates += 1
            else:
                seen.add(key)
            for name, value in zip(header, row):
                if value.strip().casefold() in MISSING:
                    missing[name] += 1

    return {"rows": rows, "columns": len(header),
            "malformed_rows": malformed, "duplicate_rows": duplicates,
            "missing_by_column": dict(missing)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    print(json.dumps(audit_csv(args.csv_path), indent=2))
