"""Create a clean submission ZIP with a SHA-256 list and verify its contents."""

import argparse
import hashlib
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".runtime",
    ".idea",
    "output",
    "accounts.tmp",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path, default=ROOT.parent / "task6_komissarova.zip"
    )
    args = parser.parse_args()
    target = args.output.resolve()
    entries = {}
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if (
            any(part in EXCLUDED for part in rel.parts)
            or path.is_symlink()
            or not path.is_file()
        ):
            continue
        if (
            path.name == ".DS_Store"
            or path.suffix in {".pyc", ".log"}
            or path.resolve() == target
        ):
            continue
        entries[(Path("task6_project") / rel).as_posix()] = path.read_bytes()
    checksums = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in entries.items()
    )
    entries["task6_project/SHA256SUMS.txt"] = checksums.encode()
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in entries.items():
            archive.writestr(name, data)
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise SystemExit("ZIP CRC verification failed")
        for name, data in entries.items():
            if archive.read(name) != data:
                raise SystemExit(f"ZIP verification failed: {name}")
    print(
        f"Verified {len(entries)} files in {target}; SHA-256 {hashlib.sha256(target.read_bytes()).hexdigest()}"
    )


if __name__ == "__main__":
    main()
