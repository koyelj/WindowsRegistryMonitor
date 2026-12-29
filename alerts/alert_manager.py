
import json
from pathlib import Path
from datetime import datetime


ALERT_FILE = Path("alerts/registry_alerts.json")


def generate_alerts(detection_result):
    """Generate alerts for detected registry changes."""

    changes = detection_result.get("changes", [])
    alerts = []

    for change in changes:
        change_type = change.get("change_type", "UNKNOWN")

        if change_type == "ADDED":
            severity = "HIGH"
            message = "New registry entry detected."

        elif change_type == "MODIFIED":
            severity = "HIGH"
            message = "Existing registry entry modified."

        elif change_type == "DELETED":
            severity = "MEDIUM"
            message = "Registry entry deleted."

        else:
            severity = "LOW"
            message = "Unknown registry activity detected."

        alert = {
            "timestamp": datetime.now().isoformat(),
            "severity": severity,
            "message": message,
            "registry_key": change.get("registry_key"),
            "value_name": change.get("value_name"),
            "change_type": change_type,
            "old_value": change.get("old_value"),
            "new_value": change.get("new_value")
        }

        alerts.append(alert)

    if alerts:
        ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)

        existing_alerts = []

        if ALERT_FILE.exists():
            try:
                existing_alerts = json.loads(
                    ALERT_FILE.read_text(encoding="utf-8")
                )
            except (json.JSONDecodeError, OSError):
                existing_alerts = []

        existing_alerts.extend(alerts)

        ALERT_FILE.write_text(
            json.dumps(existing_alerts, indent=4),
            encoding="utf-8"
        )

    return alerts


def get_all_alerts():
    """Return all saved registry alerts."""

    if not ALERT_FILE.exists():
        return []

    try:
        return json.loads(
            ALERT_FILE.read_text(encoding="utf-8")
        )
    except (json.JSONDecodeError, OSError):
        return []
