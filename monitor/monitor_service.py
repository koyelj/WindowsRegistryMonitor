
import time
import json
from datetime import datetime

from detector.change_detector import detect_changes
from alerts.alert_manager import generate_alerts
from database.db_manager import (
    initialize_database,
    save_registry_changes,
    save_alerts
)
from integrity.integrity_checker import check_integrity


class RegistryMonitorService:

    def __init__(self, interval=10):
        self.interval = interval
        self.running = False
        self.previous_changes = set()

        initialize_database()

    def get_change_fingerprint(self, change):
        return json.dumps(change, sort_keys=True)

    def run_check(self):
        print("\n" + "=" * 50)
        print("REGISTRY MONITORING CHECK")
        print("Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        print("=" * 50)

        detection = detect_changes()

        if detection["status"] == "NO_BASELINE":
            print("WARNING: Registry baseline not found.")
            return detection

        changes = detection.get("changes", [])

        current_fingerprints = {
            self.get_change_fingerprint(change)
            for change in changes
        }

        new_changes = [
            change for change in changes
            if self.get_change_fingerprint(change)
            not in self.previous_changes
        ]

        if new_changes:
            print("New changes detected:", len(new_changes))

            save_registry_changes(new_changes)

            alert_detection = {
                **detection,
                "changes": new_changes,
                "total_changes": len(new_changes)
            }

            alerts = generate_alerts(alert_detection)
            save_alerts(alerts)

            print("New security alerts generated:", len(alerts))

            for change in new_changes:
                print(
                    change["change_type"],
                    "-",
                    change["registry_key"],
                    "-",
                    change["value_name"]
                )

        elif changes:
            print("Existing changes detected. Duplicate alerts skipped.")

        else:
            print("No registry changes detected.")

        self.previous_changes = current_fingerprints

        integrity = check_integrity()
        print("Integrity Status:", integrity["status"])
        print("=" * 50)

        return {
            "detection": detection,
            "new_changes": new_changes,
            "integrity": integrity
        }

    def start(self):
        self.running = True

        print("Windows Registry Monitor Started")
        print("Monitoring interval:", self.interval, "seconds")
        print("Press CTRL+C to stop monitoring.")

        try:
            while self.running:
                self.run_check()
                time.sleep(self.interval)

        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")

        finally:
            self.running = False


if __name__ == "__main__":
    service = RegistryMonitorService(interval=10)
    service.start()
