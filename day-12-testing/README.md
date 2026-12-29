# Day 12 — Python Testing

Practiced unit testing a security alert function using Python's built-in unittest module.

## Run

```bash
python3 -m unittest -v
```

## Results

| Failed attempts | Expected alert |
|---:|---|
| 4 | No |
| 5 | Yes |
| 6 | Yes |

All three tests passed after restoring the alert threshold to 5. Changing it to 6 caused the boundary test to fail.

## Evidence

![Three passing unit tests](evidence/Lab_day12.png)
