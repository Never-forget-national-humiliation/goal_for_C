"""Check local research archives against the published index; offline, read-only."""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()


def check(folder, entry):
    name = entry["archive"]
    if Path(name).name != name or not name.endswith(".zip"):
        raise ValueError(f"Unexpected archive name: {name}")
    file = folder / name
    errors = []
    with file.open("rb") as stream:
        if digest(stream) != entry["sha256"]:
            errors.append("ZIP SHA-256 mismatch")
    with zipfile.ZipFile(file) as z:
        names = z.namelist()
        if len(names) != entry["entries"] or len(names) != len(set(names)):
            errors.append("entry count or duplicate names")
        for path, expected in entry["evidence"].items():
            if path not in names:
                errors.append(f"missing {path}")
                continue
            with z.open(path) as stream:
                if digest(stream) != expected:
                    errors.append(f"changed {path}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder with the five original ZIP files")
    parser.add_argument("--index", type=Path, default=Path(__file__).resolve().parents[1]
                        / "records" / "2026-12-26.json")
    args = parser.parse_args()
    entries = json.loads(args.index.read_text(encoding="utf-8"))["snapshots"]
    if not entries:
        raise ValueError("Empty snapshot index")
    failed = False
    for entry in entries:
        try:
            errors = check(args.folder, entry)
        except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
            errors = [str(exc)]
        failed |= bool(errors)
        print(entry["id"], entry["archive"], ", ".join(errors) if errors else "OK")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
