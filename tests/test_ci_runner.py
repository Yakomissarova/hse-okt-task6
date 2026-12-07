"""The reporting wrapper must never turn a failed check into success."""

import json
import sys

from scripts.ci import run_plan


def test_failed_command_keeps_exit_code_and_stops_later_checks(tmp_path):
    sentinel = tmp_path / "should-not-exist"
    steps = [
        (
            "failure",
            [sys.executable, "-c", "import sys; print('real failure'); sys.exit(23)"],
        ),
        (
            "later",
            [
                sys.executable,
                "-c",
                f"from pathlib import Path; Path({str(sentinel)!r}).touch()",
            ],
        ),
    ]
    metadata = {"label": "regression", "started_utc": "test", "revision": "test"}
    code = run_plan(steps, tmp_path, tmp_path / "report", metadata)
    data = json.loads((tmp_path / "report/results.json").read_text())
    assert code == 23
    assert data["checks"][0]["returncode"] == 23
    assert data["checks"][1]["status"] == "NOT RUN"
    assert "real failure" in (tmp_path / "report/report.md").read_text()
    assert not sentinel.exists()


def test_successful_command_keeps_console_output(tmp_path):
    metadata = {"label": "regression", "started_utc": "test", "revision": "test"}
    code = run_plan(
        [("success", [sys.executable, "-c", "print('real output')"])],
        tmp_path,
        tmp_path / "report",
        metadata,
    )
    assert code == 0
    assert (tmp_path / "report/success.txt").read_text() == "real output\n"


def test_timeout_is_a_failure_with_a_report(tmp_path):
    metadata = {"label": "regression", "started_utc": "test", "revision": "test"}
    code = run_plan(
        [("slow", [sys.executable, "-c", "import time; time.sleep(3)"])],
        tmp_path,
        tmp_path / "report",
        metadata,
        timeout=0.05,
    )
    assert code == 124
    assert "Timeout" in (tmp_path / "report/report.md").read_text()


def test_missing_executable_is_a_failure_with_a_report(tmp_path):
    metadata = {"label": "regression", "started_utc": "test", "revision": "test"}
    code = run_plan(
        [("missing", [str(tmp_path / "missing-program")])],
        tmp_path,
        tmp_path / "report",
        metadata,
    )
    assert code == 127
    assert "Could not launch" in (tmp_path / "report/report.md").read_text()
