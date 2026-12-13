"""Evaluate an existing passive ZAP report. Never initiates network requests."""
import argparse
import json
from pathlib import Path
import sys
import yaml

RISKS = {"0": "Informational", "1": "Low", "2": "Medium", "3": "High"}


def evaluate(report, policy):
    groups = [policy[k] for k in ("block", "warn", "report")]
    if any(not isinstance(group, list) for group in groups):
        raise ValueError("Invalid policy groups")
    if sorted(risk for group in groups for risk in group) != sorted(RISKS.values()):
        raise ValueError("Policy must classify each risk exactly once")
    sites = report["site"]
    if not isinstance(sites, list) or not sites:
        raise ValueError("Report has no sites")
    blocked = False
    count = 0
    for site in sites:
        alerts = site["alerts"]
        if not isinstance(alerts, list):
            raise ValueError("Invalid alerts field")
        for alert in alerts:
            risk = RISKS[str(alert["riskcode"])]
            name = alert["alert"]
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid alert name")
            print(f"[{risk}] {name}")
            count += 1
            blocked |= risk in policy["block"]
    if count == 0:
        raise ValueError("No alerts; coverage not independently verified")
    return 10 if blocked else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--policy", type=Path, default=Path(__file__).with_name("security-policy.yaml"))
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        policy = yaml.safe_load(args.policy.read_text(encoding="utf-8"))["dast"]
        code = evaluate(report, policy)
        print("[BLOQUEADO] DAST" if code else "[OK] DAST policy check")
        return code
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        print(f"[ERROR] DAST report not validated: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
