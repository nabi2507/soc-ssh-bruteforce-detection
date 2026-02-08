# 🔐 SOC Mini Lab – SSH Brute-Force Detection & SIEM Dashboard

## 📌 Project Overview
This project demonstrates a Blue Team SOC mini lab that detects and responds to SSH brute-force attacks using real Linux authentication logs.
It includes automated alerting, firewall-based response, and a SIEM-style dashboard for monitoring incidents.

## 🏗️ Lab Architecture
- Attacker Machine: Kali Linux
- SOC / Victim Machine: Ubuntu Server
- Network: Host-Only Adapter (VirtualBox)

## 🛠️ Tools & Technologies
- Python 3
- Linux Authentication Logs
- Kali Linux (Hydra)
- Ubuntu Server
- iptables
- VirtualBox

## 📂 Project Structure
soc-lab/
├── scripts/
│   ├── bruteforce_detector_v1.py
│   └── dashboard.py
├── alerts/
│   └── alerts.log
├── logs/
└── reports/

## 🚨 Detection Logic
- Monitors /var/log/auth.log
- Extracts attacker IP from failed SSH login attempts
- Uses threshold-based detection
- Generates alerts and logs incidents

## 🔐 Automated Response
- Automatically blocks attacker IP using iptables
- Prevents further SSH access from malicious sources

## 📊 SIEM-Style Dashboard
- Reads centralized alert logs
- Aggregates alerts by attacker IP
- Displays total alerts and attack frequency
- Updates in real time

## 🧪 Attack Simulation
hydra -l testuser -P /usr/share/wordlists/rockyou.txt ssh://<ubuntu-ip>

## 🎯 Key Learning Outcomes
- SOC log monitoring
- SSH brute-force detection
- Incident response automation
- SIEM concepts and visualization
- Blue Team security workflow

## ⚠️ Disclaimer
This project was created strictly for educational and ethical purposes in a controlled lab environment.
