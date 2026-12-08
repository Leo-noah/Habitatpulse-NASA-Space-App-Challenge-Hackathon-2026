"""Generate a real example output from the synthetic check-in."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from healthcare_rule_engine import evaluate_checkin


def main():
    input_path = ROOT / "examples" / "sample_checkin.json"
    output_path = ROOT / "examples" / "sample_output.json"

    checkin = json.loads(input_path.read_text(encoding="utf-8"))
    report = evaluate_checkin(checkin)

    output_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Created: {output_path}")
    print(f"Workflow status: {report['workflow_status']}")


if __name__ == "__main__":
    main()
