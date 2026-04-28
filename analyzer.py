import sys
from collections import defaultdict

# Check input
if len(sys.argv) != 2:
    print("Usage: python3 analyzer.py <logfile>")
    exit()

log_file = sys.argv[1]

failed_attempts = defaultdict(int)
ip_activity = defaultdict(int)

with open(log_file, "r") as file:
    for line in file:
        if "failed" in line:
            parts = line.split()

            ip = parts[6]        # IP address
            user = parts[-1]     # username

            failed_attempts[user] += 1
            ip_activity[ip] += 1

print("\n🔍 Suspicious Activity Report\n")

for user, count in failed_attempts.items():
    if count >= 2:
        print(f"User: {user} | Failed Attempts: {count}")

for ip, count in ip_activity.items():
    if count >= 3:
        print(f"⚠️ Possible brute-force from IP: {ip} ({count} attempts)")
