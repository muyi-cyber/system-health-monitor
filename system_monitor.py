import os
import psutil
import shutil
from datetime import datetime
import smtplib
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#Threshold
DISK_THRESHOLD = 80

#To get CPU, RAM and Disk Usage
memory = psutil.virtual_memory().percent
cpu = psutil.cpu_percent(interval=1)
disk = shutil.disk_usage("/")

#Get disk usage relative to total capacity
disk_percent = round((disk.used / disk.total) * 100)

#Create Log Message
now=datetime.now()
log_message = f"""
Date:{now}
Disk Usage:{disk_percent}%
CPU:{round(cpu)}%
RAM:{round(memory)}%"""

#Save to a log file
with open("system_health.log","a") as file:
    file.write(log_message + "\n")
print("System Check Complete. Logged Successfully")

#Send alert if disk space is low using Gmail SMTP
if disk_percent > DISK_THRESHOLD:
    with smtplib.SMTP(host="smtp.gmail.com",port=587)as connection:
        connection.starttls()
        connection.login(user=os.getenv("sender_email"),password=os.getenv("password"))
        connection.sendmail(from_addr=os.getenv("sender_email"),to_addrs=os.getenv("receiver_email"),msg="Subject:Disk Space Alert\n\n Warning: Disk Space is critically low")
print("Alert email sent!")
        