"""Count failed sign-ins in a simulated batch of authentication events."""

# Each pair represents one sign-in attempt in the same observation window.
EVENTS = [
    ("admin", "FAILED"),
    ("guest", "FAILED"),
    ("admin", "FAILED"),
    ("salah", "SUCCESS"),
    ("admin", "FAILED"),
    ("guest", "FAILED"),
    ("admin", "FAILED"),
    ("salah", "FAILED"),
    ("admin", "FAILED"),
    ("guest", "SUCCESS"),
    ("admin", "FAILED"),
    ("guest", "FAILED"),
    ("admin", "FAILED"),
]


def count_failures(events):
    """Return a count for each user, including users with only successes."""
    counts = {}
    for username, status in events:
        if not username.strip() or status not in ("FAILED", "SUCCESS"):
            raise ValueError("Expected a username and FAILED or SUCCESS")
        counts.setdefault(username, 0)
        if status == "FAILED":
            counts[username] += 1
    return counts


def risk_level(failures):
    """Apply the lab's thresholds for review priority."""
    if failures >= 5:
        return "HIGH"
    if failures >= 3:
        return "MEDIUM"
    return "LOW"


def print_report(events):
    counts = count_failures(events)
    print("SECURITY EVENT ANALYZER | Simulated sign-ins")
    print()
    print(f"{'User':<16}{'Failures':>8}    Risk")
    for user in sorted(counts, key=counts.get, reverse=True):
        failures = counts[user]
        print(f"{user:<16}{failures:>8}    {risk_level(failures)}")
    print()
    print(f"Total failed attempts: {sum(counts.values())}")
    for user, failures in counts.items():
        if risk_level(failures) == "HIGH":
            print(f"ALERT: Review {user} ({failures} failures)")


if __name__ == "__main__":
    print_report(EVENTS)
