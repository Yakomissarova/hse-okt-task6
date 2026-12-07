"""Publish the real report, or explain why the checks never started."""

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
report = ROOT / "output/ci/report.md"
if not report.exists():
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(
        "# Проверки не запускались\n\nСм. ошибку подготовки окружения в журнале GitHub Actions. Успешный результат анализаторов отсутствует.\n"
    )
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
        summary.write(report.read_text())
        audit = report.parent / "tests-analysis/report.md"
        if audit.exists():
            summary.write("\n" + audit.read_text())
print(report)
