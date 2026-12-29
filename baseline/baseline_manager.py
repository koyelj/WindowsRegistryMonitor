
import json
from pathlib import Path
from datetime import datetime

from core.registry_monitor import collect_registry_data, calculate_hash


BASELINE_FILE = Path("baseline/registry_baseline.json")


def create_baseline():
    """Create and save a registry baseline."""
    BASELINE_FILE.parent.mkdir(parents=True, exist_ok=True)

    registry_data = collect_registry_data()

    baseline = {
        "created_at": datetime.now().isoformat(),
        "registry_hash": calculate_hash(registry_data),
        "registry_data": registry_data
    }

    BASELINE_FILE.write_text(
        json.dumps(baseline, indent=4),
        encoding="utf-8"
    )

    return baseline


def load_baseline():
    """Load saved registry baseline."""
    if not BASELINE_FILE.exists():
        return None

    try:
        return json.loads(
            BASELINE_FILE.read_text(encoding="utf-8")
        )
    except (json.JSONDecodeError, OSError):
        return None


def baseline_exists():
    """Check whether baseline file exists."""
    return BASELINE_FILE.exists()
