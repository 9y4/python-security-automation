# Day 08 — Secrets Management & Git Security

Practiced secure credential handling and prevention of accidental secret exposure.

## Objectives

- Load environment variables securely.
- Protect sensitive files using `.gitignore`.
- Detect and remove accidentally staged credentials.
- Restrict file permissions using `chmod 600`.

## Key Commands

```bash
git ls-files
git rm --cached credentials.txt
git check-ignore -v .env credentials.txt
chmod 600 .env credentials.txt
```

## Security Controls

- Confidentiality
- Least Privilege
- Preventive, Detective & Corrective Controls
- Defense in Depth

## Evidence

### Environment Variable Validation

![Environment Variables](evidence/Lab_day8.png)

### Sensitive File Protection

![Secrets Protection](evidence/Lab_day8_2.png)

## Result

Successfully prevented simulated credentials from entering Git history while preserving local files.

All credentials used in this lab were simulated.
