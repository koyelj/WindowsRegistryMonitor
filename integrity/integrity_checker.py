
from core.registry_monitor import collect_registry_data, calculate_hash
from baseline.baseline_manager import load_baseline


def check_integrity():
    """Verify registry integrity against the saved baseline."""

    baseline = load_baseline()

    if baseline is None:
        return {
            "status": "NO_BASELINE",
            "message": "Registry baseline not found."
        }

    current_data = collect_registry_data()

    baseline_hash = baseline.get("registry_hash")
    current_hash = calculate_hash(current_data)

    if baseline_hash == current_hash:
        return {
            "status": "INTEGRITY_OK",
            "message": "Registry integrity verified.",
            "baseline_hash": baseline_hash,
            "current_hash": current_hash
        }

    return {
        "status": "INTEGRITY_WARNING",
        "message": "Registry data differs from the saved baseline.",
        "baseline_hash": baseline_hash,
        "current_hash": current_hash
    }
