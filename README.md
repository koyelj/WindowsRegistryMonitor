

# Windows Registry Monitor



A Python-based Windows Registry Monitoring and Security Alert System designed to monitor registry changes, detect suspicious modifications, maintain registry integrity, and generate security reports.



## Project Overview



Windows Registry Monitor continuously monitors selected Windows Registry locations and detects changes such as added or deleted registry entries.



It uses baseline comparison and integrity verification to identify unexpected modifications and generates security alerts for detected changes.



## Features



\- \*\*Registry Monitoring:\*\* Monitors selected Windows Registry locations.

\- \*\*Baseline Management:\*\* Creates and maintains a reference snapshot of registry data.

\- \*\*Change Detection:\*\* Detects added and deleted registry entries.

\- \*\*Security Alerts:\*\* Generates alerts with severity levels.

\- \*\*Integrity Checking:\*\* Uses SHA-256 hashing to verify registry baseline integrity.

\- \*\*SQLite Database:\*\* Stores registry changes and security alerts.

\- \*\*Web Dashboard:\*\* Displays system information, monitoring status, registry changes, and alerts.

\- \*\*REST API:\*\* Provides system and security information through API endpoints.

\- \*\*Security Reports:\*\* Generates JSON and TXT reports.

\- \*\*Report Download:\*\* Allows users to download generated security reports.



## Technologies Used



\- Python

\- Flask

\- SQLite

\- psutil

\- watchdog

\- HTML

\- CSS

\- JavaScript

\- Windows Registry

\- SHA-256 Hashing



## Project Structure



```text

WindowsRegistryMonitor/

WindowsRegistryMonitor/
|
|-- alerts/
|   |-- alert_manager.py
|
|-- baseline/
|   |-- baseline_manager.py
|
|-- config/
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
|-- logs/
|
|-- monitor/
|   |-- monitor_service.py
|
|-- reports/
|   |-- report_generator.py
|
|-- screenshots/
|
|-- static/
|
|-- templates/
|
|-- main.py
|-- requirements.txt
|-- README.md


## Installation



### 1. Clone the Repository



```bash

git clone <your-github-repository-url>

cd WindowsRegistryMonitor

```



### 2. Create a Virtual Environment



```powershell

python -m venv venv

```



### 3. Activate the Virtual Environment



```powershell

.\\venv\\Scripts\\Activate.ps1

```



### 4. Install Dependencies



```powershell

python -m pip install -r requirements.txt

```



## Running the Project



### Start the Web Dashboard



```powershell

python main.py

```


### Start the Registry Monitoring Service



Open another PowerShell terminal, activate the virtual environment, navigate to the project directory, and run:



```powershell

python -m monitor.monitor\_service

```



Press `CTRL + C` to stop the monitoring service.



### Generate Security Reports



```powershell

python -m reports.report\_generator

```



Generated JSON and TXT reports are saved in the `reports` directory.



## API Endpoints



| Endpoint | Description |

|---|---|

| `/api/system` | Provides system information |

| `/api/security` | Provides security monitoring information |

| `/download/json` | Downloads the latest JSON report |

| `/download/txt` | Downloads the latest TXT report |



## Detection and Integrity Monitoring



The system compares current registry data with the stored baseline to identify registry modifications.



Detected changes are recorded in the SQLite database and security alerts are generated with appropriate severity levels.



The integrity checker uses SHA-256 hashing to verify whether the registry baseline has been modified.



## Security Reports



The application generates two report formats:



\- \*\*JSON Report:\*\* Structured security monitoring information.

\- \*\*TXT Report:\*\* Human-readable security monitoring summary.



Both reports can be downloaded directly from the web dashboard.



## Purpose



The primary objective of this project is to demonstrate Windows Registry monitoring, registry change detection, baseline integrity verification, security alert generation, and security reporting through a Python-based monitoring system.



## Disclaimer



This project is developed for educational purposes and cybersecurity laboratory demonstrations. It monitors selected registry locations under the current Windows user account. It is not intended to replace a professional endpoint detection and response (EDR) solution.




