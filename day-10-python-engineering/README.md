# Day 10 — Python Engineering

A Python script reads a simulated JSON configuration and checks four settings against a lab security baseline.

```bash
python3 config_checker.py
```

## Results

Three of four checks passed (75%). Direct root login was enabled, so that check failed. The script handles missing files and invalid JSON.

![Rendered program output showing three passing checks and one failing check](evidence/Lab_day10.png)

The screenshot shows the lab run. The configuration is a training example.
