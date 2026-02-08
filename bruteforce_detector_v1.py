import time
import os
from collections import defaultdict

LOG_FILE = "/var/log/auth.log"
ALERT_FILE = "/home/user_demo/soc-lab/alerts/alerts.log"
THRESHOLD = 5

failed_attempts = defaultdict(int)
blocked_ips = set()

print("[SOC] Advanced SSH Brute-Force Detector Running...")

with open(LOG_FILE, "r") as log:
    log.seek(0, 2)  # move to end of file (like tail -f)

    while True:
        line = log.readline()
        if not line:
            time.sleep(1)
            continue

        if "Failed password" in line:
            try:
                ip = line.split()[-4]
            except IndexError:
                continue

            failed_attempts[ip] += 1

            if failed_attempts[ip] >= THRESHOLD and ip not in blocked_ips:
                alert = f"[ALERT] Brute-force attack detected from {ip}"
                print(alert)

                with open(ALERT_FILE, "a") as f:
                    f.write(alert + "\n")

                os.system(f"iptables -A INPUT -s {ip} -j DROP")
                print(f"[ACTION] Blocked IP {ip}")

                blocked_ips.add(ip)
