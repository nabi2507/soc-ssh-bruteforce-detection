import time
from collections import defaultdict

ALERT_FILE = "/home/user_demo/soc-lab/alerts/alerts.log"

print("Starting Mini SIEM Dashboard...")

while True:
    stats = defaultdict(int)

    try:
        with open(ALERT_FILE, "r") as f:
            lines = f.readlines()

        for line in lines:
            if "from" in line:
                ip = line.strip().split()[-1]
                stats[ip] += 1

        print("\033c", end="")
        print("=== MINI SIEM DASHBOARD (SSH BRUTE FORCE) ===\n")
        print(f"Total Alerts: {len(lines)}\n")

        print("Attacker IP Summary:")
        for ip, count in stats.items():
            print(f"  {ip}  -->  {count} alerts")

        time.sleep(3)

    except KeyboardInterrupt:
        print("\nDashboard stopped.")
        break
