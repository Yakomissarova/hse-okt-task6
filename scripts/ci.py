"""Run the required checks in order, preserving every real exit code."""

import argparse
import hashlib
from datetime import datetime, timezone
from importlib.metadata import version
import json
import os
from pathlib import Path
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[1]


def check_plan(output: Path) -> list[tuple[str, list[str]]]:
    python = sys.executable
    return [
        (
            "01-black",
            [
                python,
                "-m",
                "black",
                "--check",
                "--diff",
                "src",
                "tests",
                "scripts",
                "vulture_whitelist.py",
                "vulture_tests_whitelist.py",
            ],
        ),
        ("02-flake8", [python, "-m", "flake8", "src", "--extend-ignore=CCR001"]),
        (
            "03-complexity",
            [
                python,
                "-m",
                "flake8",
                "src",
                "--select=CCR001",
                "--max-cognitive-complexity=7",
            ],
        ),
        (
            "04-pyrefly",
            [
                python,
                "-m",
                "pyrefly",
                "check",
                "--config",
                "pyrefly.toml",
                "--python-interpreter-path",
                python,
            ],
        ),
        ("05-vulture", [python, "-m", "vulture", "src", "vulture_whitelist.py"]),
        ("06-bandit", [python, "-m", "bandit", "-r", "src"]),
        (
            "07-pytest",
            [python, "-m", "pytest", "-q", "--junitxml", str(output / "pytest.xml")],
        ),
        (
            "08-tests-analysis",
            [
                python,
                "scripts/audit_tests.py",
                "--output",
                str(output / "tests-analysis"),
            ],
        ),
    ]


def execute(command: list[str], cwd: Path, timeout: float) -> tuple[int, str]:
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
        return result.returncode, result.stdout
    except subprocess.TimeoutExpired as error:
        captured = error.stdout or b""
        text = (
            captured.decode("utf-8", errors="replace")
            if isinstance(captured, bytes)
            else captured
        )
        return 124, text + f"\nTimeout after {timeout} seconds\n"
    except OSError as error:
        return 127, f"Could not launch check: {error}\n"


def write_report(output: Path, results: list[dict], metadata: dict) -> None:
    output.mkdir(parents=True, exist_ok=True)
    (output / "results.json").write_text(
        json.dumps({"metadata": metadata, "checks": results}, indent=2) + "\n"
    )
    lines = [
        "# Фактический отчёт: статический анализ и тесты",
        "",
        f"Источник запуска: {metadata['label']}",
        f"Начало (UTC): {metadata['started_utc']}",
        f"Commit: `{metadata['revision']}`",
        "",
        "## Результаты",
        "",
        "| Проверка | Статус | Код |",
        "|---|---|---|",
    ]
    for row in results:
        lines.append(f"| {row['name']} | {row['status']} | {row['returncode']} |")
    lines.extend(
        [
            "",
            "## Окружение",
            "",
            "````json",
            json.dumps(metadata, ensure_ascii=False, indent=2),
            "````",
        ]
    )
    for row in results:
        lines.extend(
            [
                "",
                f"## {row['name']}",
                "",
                "Команда: " + json.dumps(row["command"], ensure_ascii=False),
                "",
                f"Статус: {row['status']}; код: {row['returncode']}",
                "",
                "````text",
                row.get("output", "Не запускалась после ошибки предыдущей проверки."),
                "````",
            ]
        )
    (output / "report.md").write_text("\n".join(lines) + "\n")


def run_plan(
    steps: list[tuple[str, list[str]]],
    cwd: Path,
    output: Path,
    metadata: dict,
    timeout: float = 300,
) -> int:
    results = [
        {"name": name, "command": command, "status": "NOT RUN", "returncode": None}
        for name, command in steps
    ]
    write_report(output, results, metadata)
    for row in results:
        started = time.monotonic()
        code, console = execute(row["command"], cwd, timeout)
        row.update(
            status="PASS" if code == 0 else "FAIL",
            returncode=code,
            seconds=round(time.monotonic() - started, 3),
            output=console,
        )
        (output / f"{row['name']}.txt").write_text(console)
        write_report(output, results, metadata)
        print(f"{row['name']}: {row['status']} (exit {code})", flush=True)
        if code:
            print(console, flush=True)
            return code if code > 0 else 128 - code
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "output/ci")
    parser.add_argument("--label", default="local")
    args = parser.parse_args()
    output = args.output.resolve()
    revision_code, revision = execute(["git", "rev-parse", "HEAD"], ROOT, 10)
    metadata = {
        "label": args.label,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "revision": os.environ.get(
            "GITHUB_SHA", revision.strip() if revision_code == 0 else "not committed"
        ),
        "python": sys.version,
        "versions": {
            name: version(name)
            for name in [
                "black",
                "flake8",
                "flake8-cognitive-complexity",
                "pyrefly",
                "vulture",
                "bandit",
                "pytest",
                "requests",
                "javaobj-py3",
            ]
        },
    }
    checked_files = sorted(
        [
            p
            for folder in ("src", "tests", "scripts")
            for p in (ROOT / folder).rglob("*.py")
        ]
        + [
            ROOT / name
            for name in (
                ".flake8",
                "pyproject.toml",
                "pyrefly.toml",
                "pytest.ini",
                "requirements-lock.txt",
                "vulture_whitelist.py",
                "vulture_tests_whitelist.py",
                ".github/workflows/static-analysis.yml",
            )
        ]
    )
    metadata["checked_source_sha256"] = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in checked_files
    }
    java = (
        str(Path(os.environ["JAVA_HOME"]) / "bin/java")
        if os.environ.get("JAVA_HOME")
        else "java"
    )
    java_code, java_version = execute([java, "-version"], ROOT, 10)
    metadata["java"] = {"returncode": java_code, "output": java_version}
    return run_plan(check_plan(output), ROOT, output, metadata)


if __name__ == "__main__":
    raise SystemExit(main())
