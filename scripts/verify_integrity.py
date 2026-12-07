"""Verify the recovered server against its recorded SHA-256 manifest."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "docs/evidence/input-integrity.json").read_text())
expected = {row["file"]: row["sha256"] for row in manifest["server_files"]}
actual = {
    path.name: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in (ROOT / "server").glob("*.jar")
}
if expected != actual:
    raise SystemExit("Server files differ from the verified distribution")
print(
    f"Verified {len(actual)} server JARs; {manifest['shared_jar_files_byte_identical']} were byte-identical in both task distributions"
)
