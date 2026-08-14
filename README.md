# NetScope Lite 🔍

Production-style Network Diagnostics Tool built with Python for DevOps and System Administration learning.

## 🚀 Features

* ICMP Ping Reachability Check
* DNS Lookup
* TCP Port Scanner
* HTTP/HTTPS Status Checker
* Server Header Detection
* SSL Certificate Expiry Checker
* Days Remaining Calculation
* Automated Markdown Report Generator
* Professional CLI Dashboard

## 🛠 Tech Stack

* Python 3.13
* requests
* rich
* socket
* ssl
* pathlib

## 📸 Screenshots

### Project Structure

![Project Structure](screenshots/01-project-structure.png)

### Port Scan Output

![Port Scan](screenshots/05-port-scan-output.png)

### SSL Certificate Check

![SSL Check](screenshots/07-ssl-certificate-output.png)

### Automated Report Generation

![Report Generation](screenshots/08-report-generated.png)

## ▶️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/netscope-lite.git
cd netscope-lite
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ Usage

```bash
python main.py
```

Example:

```text
Enter domain or IP: google.com
```

## 📄 Sample Report

Reports are automatically generated inside the `reports/` directory.

```text
reports/report-google.com-20260814-152007.md
```

## 📚 Networking Concepts Covered

* DNS Resolution
* ICMP
* TCP Handshake
* Port Scanning
* HTTP/HTTPS
* TLS Handshake
* SSL Certificate Validation
* Troubleshooting Workflow

## 📌 Author

**Abhishek Singh Chauhan**

Aspiring DevOps Engineer | Python Automation | Networking | Linux | Cloud
