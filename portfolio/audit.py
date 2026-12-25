"""Read-only RHEL lab checks and a strict before/after comparator."""
import argparse
import json
import subprocess
from pathlib import Path

CHECKS = {
    "selinux": (["getenforce"], "Enforcing"),
    "firewall": (["systemctl", "is-active", "firewalld"], "active"),
    "auditd": (["systemctl", "is-active", "auditd"], "active"),
}
VALID = {"pass", "fail", "unknown"}


def collect(run=subprocess.run):
    results = {}
    for name, (command, expected) in CHECKS.items():
        try:
            p = run(command, capture_output=True, text=True, timeout=10, check=False)
            value = p.stdout.strip()
            # A missing unit or unsuccessful command must not be counted as a pass.
            if p.returncode == 0 and value == expected:
                status = "pass"
            elif value in {"Disabled", "Permissive", "inactive", "failed"}:
                status = "fail"
            else:
                status = "unknown"
            results[name] = status
        except (OSError, subprocess.TimeoutExpired):
            results[name] = "unknown"
    return results


def compare(before, after):
    for snapshot in (before, after):
        if not isinstance(snapshot, dict) or set(snapshot) != set(CHECKS):
            raise ValueError("Snapshots must contain exactly the same three named checks")
        if any(not isinstance(v, str) or v not in VALID for v in snapshot.values()):
            raise ValueError("Invalid check status")
    return {
        "before_pass": sum(v == "pass" for v in before.values()),
        "after_pass": sum(v == "pass" for v in after.values()),
        "improved": sorted(k for k in CHECKS if before[k] == "fail" and after[k] == "pass"),
        "regressed": sorted(k for k in CHECKS if before[k] == "pass" and after[k] == "fail"),
        "unknown": sorted(k for k in CHECKS if "unknown" in (before[k], after[k])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("collect", help="Run local read-only checks")
    p = commands.add_parser("compare", help="Compare two JSON snapshots")
    p.add_argument("before", type=Path)
    p.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        result = collect() if args.command == "collect" else compare(
            json.loads(args.before.read_text()), json.loads(args.after.read_text()))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if args.command == "compare" and (result["regressed"] or result["unknown"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
