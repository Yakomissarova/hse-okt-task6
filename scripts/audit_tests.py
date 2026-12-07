"""Keep raw test findings and fail on anything outside the reviewed cases."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], path: Path) -> subprocess.CompletedProcess:
    result = subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True, check=False, timeout=120
    )
    path.write_text(result.stdout + result.stderr)
    return result


def bandit_reason(issue: dict) -> str | None:
    filename = Path(issue["filename"]).as_posix()
    rule = issue["test_id"]
    if not filename.startswith("tests/"):
        return None
    if rule == "B101":
        return "pytest assertions are the test oracle, not production access checks"
    if rule == "B105" and any(
        value in issue["code"] for value in ('"somePassword"', '"wrongPassword"')
    ):
        return "fixed synthetic credentials for local mocks, not a real account secret"
    if filename == "tests/support/server.py" and rule in {"B404", "B603"}:
        return "owned local Java fixture; resolved executable, fixed JAR and argv, no shell"
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    raw_vulture = run(
        [sys.executable, "-m", "vulture", "tests"], output / "vulture-raw.txt"
    )
    reviewed_vulture = run(
        [sys.executable, "-m", "vulture", "tests", "vulture_tests_whitelist.py"],
        output / "vulture-reviewed.txt",
    )
    raw_bandit = run(
        [sys.executable, "-m", "bandit", "-r", "tests", "-f", "json"],
        output / "bandit-console.txt",
    )
    try:
        bandit_data = json.loads(raw_bandit.stdout)
    except json.JSONDecodeError:
        print("Bandit did not produce a valid JSON report")
        return 1
    (output / "bandit-raw.json").write_text(json.dumps(bandit_data, indent=2) + "\n")
    decisions = [
        {
            "file": issue["filename"],
            "line": issue["line_number"],
            "rule": issue["test_id"],
            "reason": bandit_reason(issue),
        }
        for issue in bandit_data["results"]
    ]
    unexpected = [item for item in decisions if item["reason"] is None]
    summary = {
        "raw_vulture_exit": raw_vulture.returncode,
        "reviewed_vulture_exit": reviewed_vulture.returncode,
        "raw_bandit_exit": raw_bandit.returncode,
        "bandit_errors": bandit_data.get("errors", []),
        "reviewed_findings": decisions,
        "unexpected_findings": unexpected,
    }
    (output / "review.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = [
        "# Дополнительный анализ tests/",
        "",
        f"Vulture raw exit: {raw_vulture.returncode}; with documented whitelist: {reviewed_vulture.returncode}",
        f"Bandit raw exit: {raw_bandit.returncode}; findings: {len(decisions)}",
        "",
        "Raw nonzero exit codes are preserved above. Only individually classified test findings are accepted.",
        "",
        "| File | Line | Rule | Decision |",
        "|---|---|---|---|",
    ]
    lines.extend(
        f"| {d['file']} | {d['line']} | {d['rule']} | {d['reason'] or 'UNREVIEWED'} |"
        for d in decisions
    )
    (output / "report.md").write_text("\n".join(lines) + "\n")
    print(
        f"Vulture: raw={raw_vulture.returncode}, reviewed={reviewed_vulture.returncode}; Bandit: raw={raw_bandit.returncode}, reviewed={len(decisions)}, unexpected={len(unexpected)}"
    )
    if (
        reviewed_vulture.returncode
        or raw_vulture.returncode not in {0, 3}
        or raw_bandit.returncode not in {0, 1}
        or bandit_data.get("errors")
        or unexpected
    ):
        print(reviewed_vulture.stdout + reviewed_vulture.stderr)
        print(json.dumps(unexpected, indent=2))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
