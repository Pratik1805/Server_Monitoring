import os
import psutil
import subprocess
import requests
import smtplib
import datetime
from dotenv import load_dotenv
from email.mime.text import MIMEText

# Load environment variables
load_dotenv()

LOG_DIR = r"C:\Users\prati\OneDrive\Desktop\Server_Health_Logs"
LOG_FILE = os.path.join(LOG_DIR, f"Server_Health_log_{datetime.date.today()}.log")

#Thresholds
CPU_THRESHOLD = 80  # in percentage
MEMORY_THRESHOLD = 80  # in percentage
DISK_THRESHOLD = 80  # in percentage
SERVICE_UIRL="http://localhost"

os.makedirs(LOG_DIR, exist_ok=True)
def log_message(message):
    """Write logs in log file"""
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(message + "\n")


def check_system_health():
    """Check CPU, Memory and DISK Usage"""
    cpu_usage=psutil.cpu_percent(interval=1)
    memory_usage=psutil.virtual_memory().percent
    disk_usage=psutil.disk_usage('/').percent

    return cpu_usage, memory_usage, disk_usage

def check_service_health():
    """Check if a web service is up"""
    try:
        response=requests.get(SERVICE_UIRL, timeout=5)
        if response.status_code==200:
            return True
    except requests.RequestException as e:
        log_message(f"{datetime.datetime.now()}: Service check failed: {e}")
        return False

def check_docker_containers():
    """Check if Docker containers are running"""
    try:
        result = subprocess.run(["docker","ps","--format", "{{.Names}}"],capture_output=True,text=True)
        containers=result.stdout.strip().split("\n")
        return containers
    except Exception as e:
        print("Docker check failed:", e)
        log_message(f"{datetime.datetime.now()}: Docker check failed: {e}")
        return []


def send_email_alert(Subject,body):
    sender=os.getenv("SENDER_EMAIL_ADDRESS")
    sender_password=os.getenv("SENDER_EMAIL_PASSWORD")
    receipent_email=os.getenv("RECEIPENT_EMAIL_ADDRESS")

    msg=MIMEText(body)
    msg["Subject"]=Subject
    msg["From"]=sender
    msg["To"]=receipent_email

    try:
        with smtplib.SMTP("smtp.gmail.com",587) as server:
            server.starttls()
            server.login(sender,sender_password)
            server.sendmail(sender,receipent_email,msg.as_string())
            return True
    except Exception as e:
        print("Failed to send email:", e)
        log_message(f"{datetime.datetime.now()}: Failed to send email: {e}")
        return False


##################### MAIN ######################################
if __name__ == "__main__":
    cpu,mem,disk=check_system_health()
    service_ok=check_service_health()
    containers=check_docker_containers()

    alert_msg = []

    if cpu > CPU_THRESHOLD:
        alert_msg.append(f"High CPU Usage: {cpu}%")
        log_message(f"{datetime.datetime.now()}: High CPU Usage: {cpu}%")
    if mem > MEMORY_THRESHOLD:
        alert_msg.append(f"High Memory Usage: {mem}%")
        log_message(f"{datetime.datetime.now()}: High MEMORY Usage: {cpu}%")
    if disk > DISK_THRESHOLD:
        alert_msg.append(f"High Disk Usage: {disk}%")
        log_message(f"{datetime.datetime.now()}: High DISK Usage: {cpu}%")

    if not service_ok:
        alert_msg.append(f"Service at {SERVICE_UIRL} is down")
        log_message(f"{datetime.datetime.now()}: Service at {SERVICE_UIRL} is down")
    
    if not containers:
        alert_msg.append("No running Docker containers found")
        log_message(f"{datetime.datetime.now()}: No running Docker containers found")
    
    if alert_msg:
        flag=send_email_alert("Server Health Alert","\n".join(alert_msg))
        if flag :
            log_message(f"{datetime.datetime.now()}: Alert email sent")
    else:
        print("All systems are healthy")
        log_message(f"{datetime.datetime.now()}: All systems are healthy")