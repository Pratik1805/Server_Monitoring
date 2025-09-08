# Server Monitoring Script

This Python script monitors server health by checking CPU, memory, and disk usage against defined thresholds. It also verifies the availability of a specific service and running Docker containers. Alerts are logged and optionally sent via email if issues are detected.

## Prerequisites

Before running the script, ensure the following:

1. **Python Installed**: Python 3.6 or higher is required.
2. **Docker Installed**: If monitoring Docker containers, ensure Docker is installed and running.
3. **SMTP Credentials**: If email alerts are enabled, you need a valid email account and app-specific password (e.g., for Gmail).

## Required Python Packages

Install the following Python packages:

```bash
pip install psutil requests

-->psutil: For monitoring CPU, memory, and disk usage.

-->requests: For checking the availability of a specific service.


## Configuration

    1. Thresholds:

        Update the CPU, memory, and disk usage thresholds in the script as per your requirements.

    2. Service URL:

        Replace SERVICE_UIRL in the script with the URL of the service you want to monitor.

    3. Email Alerts:

        Set the sender, sender_password, and receipent_email variables with appropriate values for email notifications.

## How to Run
    1. Clone or download the script to your local machine.
    2. Open a terminal and navigate to the script's directory.
    3. Run the script using the following command:
            python Server_Monitor.py

## Logs
    Alerts and server health information are logged in the script's output or a log file (if implemented).
## Notes
    Ensure the script has the necessary permissions to access system resources.
    If using Gmail for email alerts, enable "Allow less secure apps" or use an app-specific password.
```
