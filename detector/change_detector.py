from datetime import datetime

from core.registry_monitor import (
    collect_registry_data,
    calculate_hash
)

from baseline.baseline_manager import load_baseline


def detect_changes():
    """Detect added, modified and deleted registry entries."""

    baseline = load_baseline()

    if baseline is None:
        return {
            "status": "NO_BASELINE",
            "message": "Please create a registry baseline first.",
            "total_changes": 0,
            "changes": []
        }

    old_data = baseline.get("registry_data", {})
    current_data = collect_registry_data()

    changes = []

    for key_name in set(old_data) | set(current_data):

        old_values = old_data.get(key_name, {})
        new_values = current_data.get(key_name, {})

        for value_name, old_value in old_values.items():

            if value_name not in new_values:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change_type": "DELETED",
                    "old_value": old_value,
                    "new_value": None
                })

            elif old_value != new_values[value_name]:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change_type": "MODIFIED",
                    "old_value": old_value,
                    "new_value": new_values[value_name]
                })

        for value_name, new_value in new_values.items():

            if value_name not in old_values:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change_type": "ADDED",
                    "old_value": None,
                    "new_value": new_value
                })

    return {
        "status": "CHANGES_DETECTED" if changes else "CLEAN",
        "checked_at": datetime.now().isoformat(),
        "baseline_hash": baseline.get("registry_hash"),
        "current_hash": calculate_hash(current_data),
        "total_changes": len(changes),
        "changes": changes
    }