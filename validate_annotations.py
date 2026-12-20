"""Validate a shot boundary annotation CSV file.

Usage:
    python validate_annotations.py example_annotations.csv

Checks every row against the rules in GUIDELINE.md and prints a
summary. Exits with code 1 if any errors are found.
"""

import csv
import sys
from collections import Counter

REQUIRED_COLUMNS = ["video_id", "boundary_id", "type", "start_time", "end_time", "notes"]
VALID_TYPES = {"cut", "fade_in", "fade_out", "dissolve", "wipe", "other"}
CLOSE_GAP_SECONDS = 0.5


def validate(path):
    errors = []
    warnings = []
    type_counts = Counter()

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            return [f"Missing columns: {', '.join(missing)}"], [], type_counts
        rows = list(reader)

    previous_end = {}
    for line_no, row in enumerate(rows, start=2):  # line 1 is the header
        video = row["video_id"].strip()
        btype = row["type"].strip()

        if btype not in VALID_TYPES:
            errors.append(f"Line {line_no}: unknown type '{btype}'")
            continue

        try:
            start = float(row["start_time"])
            end = float(row["end_time"])
        except ValueError:
            errors.append(f"Line {line_no}: start_time and end_time must be numbers")
            continue

        if start < 0:
            errors.append(f"Line {line_no}: start_time cannot be negative")
        if btype == "cut" and start != end:
            errors.append(f"Line {line_no}: a cut must have start_time equal to end_time")
        if btype != "cut" and end <= start:
            errors.append(f"Line {line_no}: a {btype} must have end_time after start_time")
        if btype == "other" and not row["notes"].strip():
            errors.append(f"Line {line_no}: type 'other' needs a description in notes")

        if video in previous_end:
            prev = previous_end[video]
            if start < prev:
                errors.append(f"Line {line_no}: overlaps or is out of order with the previous boundary")
            elif start - prev < CLOSE_GAP_SECONDS:
                warnings.append(f"Line {line_no}: within {CLOSE_GAP_SECONDS}s of the previous boundary, double-check it")
        previous_end[video] = end
        type_counts[btype] += 1

    return errors, warnings, type_counts


def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_annotations.py <annotations.csv>")
        sys.exit(2)

    errors, warnings, type_counts = validate(sys.argv[1])

    print(f"Boundaries checked: {sum(type_counts.values())}")
    for btype, count in sorted(type_counts.items()):
        print(f"  {btype}: {count}")

    for w in warnings:
        print(f"WARNING  {w}")
    for e in errors:
        print(f"ERROR    {e}")

    if errors:
        print(f"\n{len(errors)} error(s) found.")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
