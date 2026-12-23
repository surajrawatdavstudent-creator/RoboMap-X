# RoboMap-X scan log checker

The checker catches malformed and out-of-range samples before a manual scan is used by later mapping code. It is designed for the current project stage: reading distance and a relative scan angle, then saving timestamped measurements from a laptop or serial-capture workflow.

## CSV format

Use this exact header:

```csv
elapsed_ms,angle_deg,distance_mm
0,-45,532
180,-30,487
360,-15,451
```

- `elapsed_ms`: non-negative integer elapsed time; each sample must be later than the previous one.
- `angle_deg`: finite relative scan angle from -180 through 180 degrees.
- `distance_mm`: finite distance in millimetres. The default accepted range is 20–4000 mm, matching the intended HC-SR04 working range used for this first-pass log check. Real readings can be less reliable near range limits and depend on the module and setup.

Keep one row per scan sample. Do not put units or comments into numeric cells. A rejected line is reported with its line number; it is not silently removed.

## Run it

Python 3.10 or newer is recommended. No third-party package is needed.

```bash
python tools/scan_log/validate_scan.py examples/sample_scan.csv
```

A clean log exits with status 0 and prints a small summary. A log with invalid data exits with status 1 and prints each problem. A file-access error exits with status 2.

To change the allowed distance interval:

```bash
python tools/scan_log/validate_scan.py scan.csv --min-distance-mm 30 --max-distance-mm 3500
```

## Scope and limits

This tool validates the CSV structure, timestamp order and configured numeric ranges. It does not calibrate sensors, detect obstacles, infer room geometry, correct IMU drift, or prove the physical sensor is functioning. The current RoboMap-X checkpoint still requires real MPU-6050 and HC-SR04 readings before a scan can be treated as measured evidence.
