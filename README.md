# System Health Monitor

A lightweight Python utility designed to monitor CPU, RAM, and Disk Usage. It logs system vitals to a local file and sends an automated email alert when disk space crosses a critical threshold.

## Features

- Lightweight: Uses minimal system resources, making it ideal for background execution on servers or Raspberry Pis.
- Real-time Monitoring: Tracks CPU load, memory consumption, and disk availability using the psutil and shutil libraries.
- Persistent Logging: Automatically appends stats to system_health.log with timestamps for easy debugging.
- Automated Alerts: Sends a secure email notification via Gmail SMTP when disk usage exceeds 80%.
- Security Focused: Uses python-dotenv to keep sensitive email credentials hidden from the source code.

---

## Getting Started

### 1. Prerequisites

You will need Python 3.x installed. Install the required dependencies using pip:
pip install psutil python-dotenv

### 2. Configuration

Create a file named .env in the root directory and add your credentials:
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_16_character_app_password
RECEIVER_EMAIL=admin_email@gmail.com

Note: You must use a Google "App Password" if you are using Gmail.

### 3. Usage

Run the script manually from your terminal:
python system_monitor.py

---

## Log Format

The system_health.log file will store data in the following format:
Date: 2026-02-27 17:20:00
Disk Usage: 45%
CPU: 12%
RAM: 32%

---

## Security

This project includes a .gitignore file to ensure that your .env (secrets) and system_health.log (data) are never uploaded to a public repository.

---

## License

Distributed under the MIT License.
