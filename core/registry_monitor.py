
import hashlib
import json
import platform
from datetime import datetime
from pathlib import Path

try:
    import winreg
    WINDOWS_REGISTRY_AVAILABLE = True
except ImportError:
    winreg = None
    WINDOWS_REGISTRY_AVAILABLE = False


BASELINE_FILE = Path("baseline/registry_baseline.json")


if WINDOWS_REGISTRY_AVAILABLE:
    REGISTRY_PATHS = {
        "Run": (
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run"
        ),
        "RunOnce": (
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\RunOnce"
        ),
        "Test": (
            winreg.HKEY_CURRENT_USER,
            r"Software\WindowsRegistryMonitor\Test"
        ),
    }
else:
    REGISTRY_PATHS = {}


def read_registry_key(root, subkey):
    results = {}

    if not WINDOWS_REGISTRY_AVAILABLE:
        return results

    try:
        with winreg.OpenKey(root, subkey, 0, winreg.KEY_READ) as key:
            index = 0

            while True:
                try:
                    name, value, value_type = winreg.EnumValue(key, index)
                    results[name] = {
                        "value": str(value),
                        "type": value_type
                    }
                    index += 1
                except OSError:
                    break

    except FileNotFoundError:
        return {}

    return results


def collect_registry_data():
    if not WINDOWS_REGISTRY_AVAILABLE:
        return {}

    data = {}

    for name, (root, subkey) in REGISTRY_PATHS.items():
        data[name] = read_registry_key(root, subkey)

    return data


def calculate_hash(data):
    raw = json.dumps(data, sort_keys=True).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def save_baseline():
    if not WINDOWS_REGISTRY_AVAILABLE:
        return {
            "status": "UNSUPPORTED_PLATFORM",
            "message": "Windows Registry monitoring is only available on Windows."
        }

    BASELINE_FILE.parent.mkdir(parents=True, exist_ok=True)

    data = collect_registry_data()

    baseline = {
        "created_at": datetime.now().isoformat(),
        "registry_hash": calculate_hash(data),
        "registry_data": data
    }

    BASELINE_FILE.write_text(
        json.dumps(baseline, indent=4),
        encoding="utf-8"
    )

    return baseline


def check_registry_changes():
    if not WINDOWS_REGISTRY_AVAILABLE:
        return {
            "status": "UNSUPPORTED_PLATFORM",
            "message": "Live Registry monitoring requires a Windows operating system.",
            "checked_at": datetime.now().isoformat(),
            "changes": [],
            "total_changes": 0
        }

    if not BASELINE_FILE.exists():
        return {
            "status": "NO_BASELINE",
            "message": "Create a baseline before monitoring."
        }

    baseline = json.loads(
        BASELINE_FILE.read_text(encoding="utf-8")
    )

    current_data = collect_registry_data()
    changes = []

    for key_name in REGISTRY_PATHS:
        old_values = baseline["registry_data"].get(key_name, {})
        new_values = current_data.get(key_name, {})

        for value_name in old_values:
            if value_name not in new_values:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change": "DELETED"
                })

            elif old_values[value_name] != new_values[value_name]:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change": "MODIFIED"
                })

        for value_name in new_values:
            if value_name not in old_values:
                changes.append({
                    "registry_key": key_name,
                    "value_name": value_name,
                    "change": "ADDED"
                })

    return {
        "status": "CHANGES_DETECTED" if changes else "CLEAN",
        "checked_at": datetime.now().isoformat(),
        "changes": changes,
        "total_changes": len(changes)
    }
