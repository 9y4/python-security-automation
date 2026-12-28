# Day 11 — Python Security Log Analyzer

A Python script that analyzes simulated authentication logs, counts failed login attempts by IP address, and generates security alerts.

## Features

- Reads security logs from a file.
- Extracts IP addresses from failed login events.
- Counts failed attempts per IP address.
- Generates alerts when an IP reaches 5 failed attempts.

## Run

```bash
python3 log_analyzer.py
```

## Results

| IP Address | Failed Attempts | Alert |
|---|---:|---|
| 192.168.1.10 | 6 | YES |
| 192.168.1.20 | 2 | NO |

## Security Principle

The script demonstrates a detective control by identifying repeated authentication failures for further investigation.

## Evidence

![Security Log Report](evidence/Lab_day11.png)
