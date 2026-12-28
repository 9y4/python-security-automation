import json

try:
    with open("config.json", "r") as file:
        config = json.load(file)

except FileNotFoundError:
    print("Configuration file not found")
    exit(1)

except json.JSONDecodeError:
    print("Invalid JSON file")
    exit(1)

print("SECURITY CONFIGURATION REPORT")

passed = 0

if config["mfa_enabled"] == True:
    print("MFA Enabled: PASS")
    passed = passed + 1
else:
    print("MFA Enabled: FAIL")

if config["root_login"] == False:
    print("Root Login Disabled: PASS")
    passed = passed + 1
else:
    print("Root Login Disabled: FAIL")

if config["password_length"] >= 12:
    print("Password Policy: PASS")
    passed = passed + 1
else:
    print("Password Policy: FAIL")

if config["logging_enabled"] == True:
    print("Logging Enabled: PASS")
    passed = passed + 1
else:
    print("Logging Enabled: FAIL")

score = passed / 4 * 100

print("Passed:", passed, "/ 4")
print("Compliance Score:", score, "%")
