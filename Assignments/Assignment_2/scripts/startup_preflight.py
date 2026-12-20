from pathlib import Path
import hashlib
import json
import sys

WORKSPACE = Path(
    "/content/drive/MyDrive/Stage2_Project/workspace"
)

MANIFEST = WORKSPACE / "reports/WORKSPACE_MANIFEST_SHA256.json"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

print("STAGE 2 WORKSPACE PREFLIGHT")
print("=" * 45)

if not WORKSPACE.exists():
    print("ERROR: Workspace not found.")
    sys.exit(1)

if not MANIFEST.is_file():
    print("ERROR: Manifest not found.")
    sys.exit(1)

with open(MANIFEST, "r", encoding="utf-8") as f:
    manifest = json.load(f)

verified = []
missing = []
mismatched = []
unexpected = []

expected_paths = set()

for entry in manifest["files"]:
    relative = entry["path"]
    expected_paths.add(relative)
    path = WORKSPACE / relative

    if not path.is_file():
        missing.append(relative)
        continue

    if path.stat().st_size != entry["size_bytes"]:
        mismatched.append(relative + " [size]")
        continue

    if sha256(path) != entry["sha256"]:
        mismatched.append(relative + " [SHA256]")
        continue

    verified.append(relative)

for path in WORKSPACE.rglob("*"):
    if not path.is_file() or path == MANIFEST:
        continue

    relative = path.relative_to(WORKSPACE).as_posix()

    if relative not in expected_paths:
        unexpected.append(relative)

print("Expected files:", len(expected_paths))
print("Verified:", len(verified))
print("Missing:", len(missing))
print("Mismatched:", len(mismatched))
print("Unexpected:", len(unexpected))

for item in missing:
    print("MISSING:", item)

for item in mismatched:
    print("MISMATCH:", item)

for item in unexpected:
    print("UNEXPECTED:", item)

if missing or mismatched or unexpected:
    print("\nPREFLIGHT: ATTENTION REQUIRED")
    sys.exit(1)

print("\nPREFLIGHT: PASSED")
