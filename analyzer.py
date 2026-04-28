log_file = "sample.log"

failed_attempts = {}

with open(log_file, "r") as file:
    for line in file:
        if "failed" in line:
            parts = line.split()
            user = parts[-1]

            if user in failed_attempts:
                failed_attempts[user] += 1
            else:
                failed_attempts[user] = 1

print("Suspicious Activity Report:\n")

for user, count in failed_attempts.items():
    if count >= 2:
        print(f"User: {user} | Failed Attempts: {count}")
