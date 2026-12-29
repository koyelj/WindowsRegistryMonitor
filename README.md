
# Windows Registry Monitor

**A Python-Based Windows Registry Monitoring and Security Alert System**

Windows Registry Monitor is a cybersecurity project developed using Python to monitor selected Windows Registry locations, detect unexpected registry modifications, verify baseline integrity, and generate security alerts.

The system provides a web-based dashboard for monitoring registry activities and viewing security information in real time.

---

## Project Overview

Windows Registry Monitor helps identify suspicious changes in selected Windows Registry locations by comparing current registry data against a previously created baseline.

It records detected changes, generates security alerts, stores monitoring information in an SQLite database, and provides downloadable security reports.

## Key Features

- **Registry Monitoring:** Monitors selected Windows Registry locations.
- **Baseline Management:** Creates and maintains a reference snapshot of registry data.
- **Change Detection:** Identifies added and deleted registry entries.
- **Security Alert Generation:** Generates alerts with severity levels.
- **Integrity Verification:** Uses SHA-256 hashing to verify baseline integrity.
- **Database Management:** Stores registry changes and security alerts using SQLite.
- **Web Dashboard:** Displays system information, registry monitoring status, and security alerts.
- **REST API:** Provides system and security information through API endpoints.
- **Security Reporting:** Generates JSON and TXT security reports.
- **Report Download:** Allows users to download generated reports from the dashboard.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web dashboard and API |
| SQLite | Database management |
| psutil | System information monitoring |
| watchdog | File system monitoring dependency |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard functionality |
| SHA-256 | Integrity verification |

---

## Project Structure

```text
WindowsRegistryMonitor/
|
|-- alerts/
|   |-- alert_manager.py
|
|-- baseline/
|   |-- baseline_manager.py
|
|-- core/
|   |-- registry_monitor.py
|
|-- database/
|   |-- db_manager.py
|
|-- detector/
|   |-- change_detector.py
|
|-- integrity/
|   |-- integrity_checker.py
|
|-- monitor/
|   |-- monitor_service.py
|
|-- reports/
|   |-- report_generator.py
|
|-- screenshots/
|   |-- dashboard.png
|   |-- dashboard1.png
|
|-- main.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/koyelj/WindowsRegistryMonitor.git
cd WindowsRegistryMonitor
```

### 2. Create a Virtual Environment

```powershell
python -m venv venv
```

### 3. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Required Dependencies

```powershell
python -m pip install -r requirements.txt
```

---

## Running the Application

### 1. Start the Web Dashboard

```powershell
python main.py
```

Open the dashboard in your browser:

```text
http://127.0.0.1:5000
```

### 2. Start the Registry Monitoring Service

Open another PowerShell terminal, activate the virtual environment, navigate to the project directory, and execute:

```powershell
python -m monitor.monitor_service
```

Press `CTRL + C` to stop the monitoring service.

### 3. Generate Security Reports

```powershell
python -m reports.report_generator
```

Generated JSON and TXT reports are stored in the `reports` directory.

---

## API Endpoints

| Endpoint | Description |
|---|---|
| `/api/system` | Provides system information |
| `/api/security` | Provides security monitoring information |
| `/download/json` | Downloads the latest JSON report |
| `/download/txt` | Downloads the latest TXT report |

---

## Project Screenshots

### Dashboard - System Monitoring

![Windows Registry Monitor Dashboard](screenshots/dashboard.png)

### Dashboard - Security Monitoring

![Windows Registry Monitor Security Dashboard](screenshots/dashboard1.png)

---

## Security Monitoring and Integrity Verification

The application compares current registry information with the stored baseline to identify unexpected modifications.

Detected changes are recorded in the database, and security alerts are generated with corresponding severity levels.

The integrity checker uses SHA-256 hashing to verify the integrity of the stored baseline.

---

## Security Reports

The application supports two report formats:

- **JSON Report:** Provides structured security monitoring information.
- **TXT Report:** Provides a human-readable security monitoring summary.

Both reports can be downloaded directly from the web dashboard.

---

## Project Objective

The main objective of this project is to demonstrate practical cybersecurity concepts, including Windows Registry monitoring, change detection, baseline integrity verification, security alert generation, database management, and security reporting.

---

## Disclaimer

This project is developed for educational purposes and cybersecurity laboratory demonstrations.

It monitors selected Windows Registry locations under the current Windows user account. It is not intended to replace a professional Endpoint Detection and Response (EDR) solution.


---

## Deployment

The web dashboard is configured for deployment using Render and Gunicorn.

**Deployment Platform:** Render

**Build Command:**
```bash
pip install -r requirements.txt
```

**Start Command:**
```bash
gunicorn main:app
```

**Public Deployment URL:** To be added after successful deployment.

### Deployment Compatibility

The dashboard supports deployment on Linux hosting environments. However, live Windows Registry monitoring requires a Windows operating system.

The hosted Linux dashboard is intended for demonstration purposes and does not directly monitor the user's local Windows Registry.

For full Registry monitoring functionality, run the application locally on Windows.
