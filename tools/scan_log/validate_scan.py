#!/usr/bin/env python3
"""Validate RoboMap-X distance-scan CSV logs before mapping."""

from __future__ import annotations

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

EXPECTED_COLUMNS = ("elapsed_ms", "angle_deg", "distance_mm")
DEFAULT_MIN_DISTANCE_MM = 20.0
DEFAULT_MAX_DISTANCE_MM = 4000.0


@dataclass(frozen=True)
class ScanRow:
    line: int
    elapsed_ms: int
    angle_deg: float
    distance_mm: float


def validate_stream(
    stream: TextIO,
    *,
    min_distance_mm: float = DEFAULT_MIN_DISTANCE_MM,
    max_distance_mm: float = DEFAULT_MAX_DISTANCE_MM,
) -> tuple[list[ScanRow], list[str]]:
    """Return valid rows and readable errors; never silently drop a bad row."""
    rows: list[ScanRow] = []
    errors: list[str] = []
    reader = csv.DictReader(stream)

    if reader.fieldnames is None:
        return rows, ["line 1: file is empty; expected header: " + ",".join(EXPECTED_COLUMNS)]

    header = tuple(name.strip() for name in reader.fieldnames)
    if header != EXPECTED_COLUMNS:
        return rows, [
            "line 1: expected columns "
            + ",".join(EXPECTED_COLUMNS)
            + "; found "
            + ",".join(header)
        ]

    previous_time: int | None = None
    for line, raw in enumerate(reader, start=2):
        try:
            elapsed = int((raw["elapsed_ms"] or "").strip())
            angle = float((raw["angle_deg"] or "").strip())
            distance = float((raw["distance_mm"] or "").strip())
        except (TypeError, ValueError):
            errors.append(f"line {line}: elapsed_ms must be an integer; angle_deg and distance_mm must be numbers")
            continue

        row_errors: list[str] = []
        if elapsed < 0:
            row_errors.append("elapsed_ms must be zero or greater")
        if previous_time is not None and elapsed <= previous_time:
            row_errors.append("elapsed_ms must increase from one row to the next")
        if not math.isfinite(angle) or not -180.0 <= angle <= 180.0:
            row_errors.append("angle_deg must be finite and between -180 and 180")
        if not math.isfinite(distance) or not min_distance_mm <= distance <= max_distance_mm:
            row_errors.append(
                f"distance_mm must be finite and between {min_distance_mm:g} and {max_distance_mm:g}"
            )

        if row_errors:
            errors.extend(f"line {line}: {message}" for message in row_errors)
            continue

        rows.append(ScanRow(line, elapsed, angle, distance))
        previous_time = elapsed

    if not rows and not errors:
        errors.append("no scan samples found after the header")
    return rows, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a RoboMap-X CSV scan log for malformed or out-of-range samples."
    )
    parser.add_argument("csv_file", type=Path, help="CSV file with elapsed_ms,angle_deg,distance_mm columns")
    parser.add_argument("--min-distance-mm", type=float, default=DEFAULT_MIN_DISTANCE_MM)
    parser.add_argument("--max-distance-mm", type=float, default=DEFAULT_MAX_DISTANCE_MM)
    args = parser.parse_args(argv)

    if (
        not math.isfinite(args.min_distance_mm)
        or not math.isfinite(args.max_distance_mm)
        or args.min_distance_mm <= 0
        or args.max_distance_mm < args.min_distance_mm
    ):
        parser.error("distance limits must be finite, positive, and max must be >= min")

    try:
        with args.csv_file.open("r", encoding="utf-8", newline="") as stream:
            rows, errors = validate_stream(
                stream,
                min_distance_mm=args.min_distance_mm,
                max_distance_mm=args.max_distance_mm,
            )
    except OSError as exc:
        print(f"error: cannot read {args.csv_file}: {exc}", file=sys.stderr)
        return 2

    if errors:
        print(f"INVALID: {len(errors)} problem(s); {len(rows)} valid sample(s).")
        for error in errors:
            print(f"- {error}")
        return 1

    angles = [row.angle_deg for row in rows]
    distances = [row.distance_mm for row in rows]
    duration = rows[-1].elapsed_ms - rows[0].elapsed_ms
    print(f"VALID: {len(rows)} samples")
    print(f"Time span: {duration} ms")
    print(f"Angle span: {min(angles):g} to {max(angles):g} degrees")
    print(f"Distance span: {min(distances):g} to {max(distances):g} mm")
    print("Note: validation checks file structure and configured limits; it does not prove sensor accuracy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
