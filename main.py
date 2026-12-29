
from flask import Flask, render_template_string, jsonify, send_file, abort
import psutil
import platform
from datetime import datetime
from pathlib import Path

from detector.change_detector import detect_changes
from alerts.alert_manager import get_all_alerts
from integrity.integrity_checker import check_integrity
from database.db_manager import (
    initialize_database,
    get_recent_changes,
    get_recent_alerts
)

app = Flask(__name__)

initialize_database()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Windows Registry Monitor</title>
    <meta http-equiv="refresh" content="10">
    <style>
        * { box-sizing: border-box; }

        body {
            background: #101827;
            color: #ffffff;
            font-family: Arial, sans-serif;
            padding: 30px;
            margin: 0;
        }

        h1 { color: #38bdf8; }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 18px;
        }

        .card {
            background: #1e293b;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 18px;
            overflow-wrap: anywhere;
        }

        .status { color: #22c55e; }
        .warning { color: #f87171; }
        .muted { color: #94a3b8; }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
        }

        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #334155;
        }

        th { color: #38bdf8; }

        .section-title {
            color: #38bdf8;
            margin-top: 30px;
        }

        .download-btn {
            display: inline-block;
            background: #0284c7;
            color: white;
            padding: 12px 18px;
            margin: 8px 8px 8px 0;
            border-radius: 7px;
            text-decoration: none;
            font-weight: bold;
        }

        .download-btn:hover {
            background: #0369a1;
        }

        @media(max-width: 600px) {
            body { padding: 15px; }
            table { font-size: 12px; }
            th, td { padding: 7px; }
        }
    </style>
</head>

<body>

<h1>Windows Registry Monitor</h1>
<p class="muted">Advanced Registry Security Monitoring Dashboard</p>

<div class="grid">

    <div class="card">
        <h2>System Information</h2>
        <p>Operating System: {{ os }}</p>
        <p>Computer: {{ computer }}</p>
        <p>Processor: {{ processor }}</p>
    </div>

    <div class="card">
        <h2>System Monitoring</h2>
        <p>CPU Usage: {{ cpu }}%</p>
        <p>RAM Usage: {{ ram }}%</p>
        <p class="status">Dashboard Active</p>
    </div>

    <div class="card">
        <h2>Registry Monitoring</h2>
        <p>Total Changes Recorded: {{ total_changes }}</p>
        <p>Recent Changes: {{ recent_count }}</p>
        <p>Detection Status:
            <span class="{{ 'status' if detection_status == 'CLEAN' else 'warning' }}">
                {{ detection_status }}
            </span>
        </p>
    </div>

    <div class="card">
        <h2>Security Alerts</h2>
        <p>Total Alerts: {{ total_alerts }}</p>
        <p>Recent Alerts: {{ recent_alerts|length }}</p>
        <p>High Severity: {{ high_alerts }}</p>
        <p>Medium Severity: {{ medium_alerts }}</p>
    </div>

    <div class="card">
        <h2>Integrity Monitoring</h2>
        <p class="{{ 'status' if integrity_status == 'INTEGRITY_OK' else 'warning' }}">
            {{ integrity_status }}
        </p>
        <p>{{ integrity_message }}</p>
    </div>

</div>

<h2 class="section-title">Security Reports</h2>

<div class="card">
    <p>Download generated registry monitoring and security alert reports.</p>

    <a class="download-btn" href="/download/json">
        Download JSON Report
    </a>

    <a class="download-btn" href="/download/txt">
        Download TXT Report
    </a>
</div>

<h2 class="section-title">Recent Registry Changes</h2>

<div class="card">
<table>
    <tr>
        <th>Registry Key</th>
        <th>Value Name</th>
        <th>Change Type</th>
        <th>Timestamp</th>
    </tr>

    {% for change in changes %}
    <tr>
        <td>{{ change.registry_key }}</td>
        <td>{{ change.value_name }}</td>
        <td>{{ change.change_type }}</td>
        <td>{{ change.timestamp }}</td>
    </tr>
    {% else %}
    <tr><td colspan="4">No registry changes recorded.</td></tr>
    {% endfor %}
</table>
</div>

<h2 class="section-title">Recent Security Alerts</h2>

<div class="card">
<table>
    <tr>
        <th>Severity</th>
        <th>Message</th>
        <th>Registry Key</th>
        <th>Value Name</th>
        <th>Timestamp</th>
    </tr>

    {% for alert in alerts %}
    <tr>
        <td>{{ alert.severity }}</td>
        <td>{{ alert.message }}</td>
        <td>{{ alert.registry_key }}</td>
        <td>{{ alert.value_name }}</td>
        <td>{{ alert.timestamp }}</td>
    </tr>
    {% else %}
    <tr><td colspan="5">No security alerts recorded.</td></tr>
    {% endfor %}
</table>
</div>

<p class="muted">Last Updated: {{ time }}</p>
<p class="muted">Dashboard automatically refreshes every 10 seconds.</p>

</body>
</html>
"""


def get_dashboard_data():
    detection = detect_changes()
    integrity = check_integrity()

    changes = get_recent_changes(10)
    alerts = get_recent_alerts(10)
    all_alerts = get_all_alerts()

    return {
        "detection": detection,
        "integrity": integrity,
        "changes": changes,
        "alerts": alerts,
        "total_changes": len(changes),
        "total_alerts": len(all_alerts),
        "high_alerts": sum(
            1 for a in all_alerts if a.get("severity") == "HIGH"
        ),
        "medium_alerts": sum(
            1 for a in all_alerts if a.get("severity") == "MEDIUM"
        )
    }


@app.route("/")
def dashboard():
    data = get_dashboard_data()

    detection_status = data["detection"].get("status", "UNKNOWN")
    integrity = data["integrity"]

    return render_template_string(
        HTML,
        os=platform.system() + " " + platform.release(),
        computer=platform.node(),
        processor=platform.processor() or "Unknown",
        cpu=psutil.cpu_percent(interval=0.5),
        ram=psutil.virtual_memory().percent,
        total_changes=data["total_changes"],
        recent_count=len(data["changes"]),
        detection_status=detection_status,
        total_alerts=data["total_alerts"],
        recent_alerts=data["alerts"],
        high_alerts=data["high_alerts"],
        medium_alerts=data["medium_alerts"],
        integrity_status=integrity.get("status", "UNKNOWN"),
        integrity_message=integrity.get("message", ""),
        changes=data["changes"],
        alerts=data["alerts"],
        time=datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )


@app.route("/download/<report_type>")
def download_report(report_type):
    if report_type not in ("json", "txt"):
        abort(404)

    report_dir = Path("reports")

    report_files = sorted(
        report_dir.glob(f"security_report_*.{report_type}"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not report_files:
        abort(404, description="No report available. Generate a report first.")

    latest_report = report_files[0]

    return send_file(
        latest_report.resolve(),
        as_attachment=True,
        download_name=latest_report.name
    )


@app.route("/api/system")
def system_info():
    return jsonify({
        "cpu_usage": psutil.cpu_percent(interval=0.5),
        "ram_usage": psutil.virtual_memory().percent,
        "timestamp": datetime.now().isoformat()
    })


@app.route("/api/security")
def security_info():
    data = get_dashboard_data()

    return jsonify({
        "detection": data["detection"],
        "integrity": data["integrity"],
        "total_changes": data["total_changes"],
        "total_alerts": data["total_alerts"],
        "recent_changes": data["changes"],
        "recent_alerts": data["alerts"]
    })


if __name__ == "__main__":
    print("=" * 45)
    print(" WINDOWS REGISTRY MONITOR")
    print(" Advanced Security Dashboard")
    print(" URL: http://127.0.0.1:5000")
    print("=" * 45)

    app.run(debug=True)
