
import json
from pathlib import Path
from datetime import datetime

from database.db_manager import get_recent_changes, get_recent_alerts


REPORT_DIR = Path("reports")


def generate_report():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    changes = get_recent_changes(1000)
    alerts = get_recent_alerts(1000)

    report_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    report_data = {
        "generated_at": report_time,
        "summary": {
            "total_changes": len(changes),
            "total_alerts": len(alerts)
        },
        "registry_changes": changes,
        "security_alerts": alerts
    }

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    json_file = REPORT_DIR / f"security_report_{timestamp}.json"
    text_file = REPORT_DIR / f"security_report_{timestamp}.txt"

    json_file.write_text(
        json.dumps(report_data, indent=4, default=str),
        encoding="utf-8"
    )

    lines = [
        "=" * 60,
        "WINDOWS REGISTRY MONITOR - SECURITY REPORT",
        "=" * 60,
        f"Generated At: {report_time}",
        "",
        "SUMMARY",
        "-" * 60,
        f"Total Registry Changes: {len(changes)}",
        f"Total Security Alerts: {len(alerts)}",
        "",
        "REGISTRY CHANGES",
        "-" * 60
    ]

    for change in changes:
        lines.extend([
            f"ID: {change.get('id')}",
            f"Registry Key: {change.get('registry_key')}",
            f"Value Name: {change.get('value_name')}",
            f"Change Type: {change.get('change_type')}",
            f"Old Value: {change.get('old_value')}",
            f"New Value: {change.get('new_value')}",
            "-" * 40
        ])

    lines.extend([
        "",
        "SECURITY ALERTS",
        "-" * 60
    ])

    for alert in alerts:
        lines.extend([
            f"ID: {alert.get('id')}",
            f"Registry Key: {alert.get('registry_key')}",
            f"Value Name: {alert.get('value_name')}",
            f"Message: {alert.get('message')}",
            f"Severity: {alert.get('severity')}",
            f"Timestamp: {alert.get('timestamp')}",
            "-" * 40
        ])

    text_file.write_text("\n".join(lines), encoding="utf-8")

    return {
        "json_report": str(json_file),
        "text_report": str(text_file),
        "total_changes": len(changes),
        "total_alerts": len(alerts)
    }


if __name__ == "__main__":
    result = generate_report()

    print("\nREPORT GENERATED SUCCESSFULLY")
    print("-" * 40)
    print("JSON Report:", result["json_report"])
    print("Text Report:", result["text_report"])
    print("Total Changes:", result["total_changes"])
    print("Total Alerts:", result["total_alerts"])
