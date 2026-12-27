users = [
    {
        "username": "admin",
        "events": ["FAILED", "FAILED", "FAILED", "FAILED", "FAILED", "FAILED", "FAILED"]
    },
    {
        "username": "guest",
        "events": ["FAILED", "FAILED", "SUCCESS", "FAILED"]
    },
    {
        "username": "salah",
        "events": ["SUCCESS", "FAILED"]
    }
]


def check_risk(attempts):
    if attempts >= 5:
        return "HIGH"
    elif attempts >= 3:
        return "MEDIUM"
    else:
        return "LOW"


total = 0

for user in users:
    username = user["username"]
    events = user["events"]
    attempts = events.count("FAILED")
    risk = check_risk(attempts)
    total = total + attempts

    print("User:", username)
    print("Failed Attempts:", attempts)
    print("Risk Level:", risk)

    if risk == "HIGH":
        print("Security Alert")

    print()

print("Total Failed Attempts:", total)
