# Day 09 — Python Fundamentals

This script counts failed sign-ins per user across 13 simulated events. It uses a dictionary for counts and a function to assign review priority.

## Run and test

From this folder, run with Python 3. No external packages are required.

```bash
python3 security_analyzer.py
python3 -m unittest -v
```

## Results

The script counted 11 failures and excluded two successful sign-ins. Only `admin` triggered an alert.

![Rendered program output showing seven failures for admin, three for guest and one for salah](evidence/Lab_day9.png)

## Security control

This detective control flags accounts for review without blocking them. The lab uses low (0–2), medium (3–4) and high (5+) thresholds within one batch. A high count alone does not establish a compromise.
