"""Check exact product ID matches between a primary and supplemental export."""

import argparse
from collections import defaultdict
import csv
from io import StringIO
import json
from pathlib import Path


DEMO_PRIMARY = "id,title\nSKU-101,Table lamp\nSKU-202,Wall lamp\n0007,Shade\nSKU-505,Desk lamp\n"
DEMO_SUPPLEMENTAL = (
    "id,custom_label_0\nSKU-101,new\nsku-202,clearance\n"
    "0007 ,new\nSKU-404,seasonal\nSKU-505,new\nSKU-505,clearance\n"
)


def read_ids(source, delimiter, feed):
    reader = csv.reader(source, delimiter=delimiter, strict=True)
    headers = next(reader, [])
    if "id" not in headers or len(headers) != len(set(headers)):
        raise ValueError(f"{feed}: expected unique column names and an 'id' column")
    id_column = headers.index("id")
    ids = defaultdict(list)
    problems = []
    rows = 0
    while True:
        line = reader.line_num + 1
        row = next(reader, None)
        if row is None:
            break
        if not row:
            continue
        rows += 1
        if len(row) != len(headers):
            problems.append({"type": "invalid_column_count", "feed": feed, "line": line})
            continue
        identifier = row[id_column]
        if not identifier.strip():
            problems.append({"type": "empty_id", "feed": feed, "line": line})
            continue
        ids[identifier].append(line)

    for identifier, lines in ids.items():
        if len(lines) > 1:
            problems.append({"type": "duplicate_id", "feed": feed, "id": identifier, "lines": lines})
    return rows, ids, problems


def audit(primary, supplemental, delimiter=","):
    primary_rows, primary_ids, issues = read_ids(primary, delimiter, "primary")
    supplemental_rows, supplemental_ids, supplemental_issues = read_ids(supplemental, delimiter, "supplemental")
    issues.extend(supplemental_issues)
    candidates = defaultdict(list)
    for identifier in primary_ids:
        candidates[identifier.strip().casefold()].append(identifier)

    exact_rows = 0
    for identifier, lines in supplemental_ids.items():
        if identifier in primary_ids:
            exact_rows += len(lines)
            continue
        possible = candidates[identifier.strip().casefold()]
        issues.append(
            {
                "type": "possible_id_match" if possible else "id_not_found",
                "feed": "supplemental",
                "id": identifier,
                "lines": lines,
                "primary_candidates": [
                    {"id": candidate, "lines": primary_ids[candidate]}
                    for candidate in possible
                ],
            }
        )
    return {
        "primary_rows": primary_rows,
        "supplemental_rows": supplemental_rows,
        "supplemental_rows_with_exact_id": exact_rows,
        "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primary", type=Path, nargs="?")
    parser.add_argument("supplemental", type=Path, nargs="?")
    parser.add_argument("--delimiter", choices=("comma", "semicolon", "tab"), default="comma")
    parser.add_argument("--demo", action="store_true", help="Audit two synthetic CSV files")
    args = parser.parse_args()
    if args.demo:
        if args.primary is not None or args.supplemental is not None:
            parser.error("--demo does not accept file paths")
    elif args.primary is None or args.supplemental is None:
        parser.error("provide both export paths or use --demo")

    try:
        if args.demo:
            report = audit(StringIO(DEMO_PRIMARY), StringIO(DEMO_SUPPLEMENTAL))
        else:
            delimiter = {"comma": ",", "semicolon": ";", "tab": "\t"}[args.delimiter]
            with args.primary.open(encoding="utf-8-sig", newline="") as primary:
                with args.supplemental.open(encoding="utf-8-sig", newline="") as supplemental:
                    report = audit(primary, supplemental, delimiter)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.exit(2, f"Audit failed: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
