"""Hash and verify the Jowiphon raw evidence locker.

This tool indexes files under evidence/raw without modifying them. It does not
inspect image contents, identify hardware, or validate the truth of claims.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
DEFAULT_RAW = Path("evidence/raw")
DEFAULT_MANIFEST = Path("evidence/manifest.json")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _raw_files(root: Path, raw_dir: Path) -> list[Path]:
    raw_root = (root / raw_dir).resolve()
    root_resolved = root.resolve()
    if raw_root != root_resolved and root_resolved not in raw_root.parents:
        raise ValueError("raw evidence directory must be inside repository root")
    if not raw_root.exists():
        return []
    files: list[Path] = []
    for current, dirs, names in os.walk(raw_root, followlinks=False):
        current_path = Path(current)
        dirs[:] = [name for name in dirs if not (current_path / name).is_symlink()]
        for name in names:
            path = current_path / name
            if path.is_symlink():
                continue
            if path.is_file():
                files.append(path)
    return sorted(files, key=lambda p: p.relative_to(root_resolved).as_posix())


def build_manifest(root: Path, raw_dir: Path = DEFAULT_RAW) -> dict[str, Any]:
    root = root.resolve()
    entries = []
    for path in _raw_files(root, raw_dir):
        relative = path.relative_to(root).as_posix()
        media_type, _ = mimetypes.guess_type(path.name)
        entries.append({
            "evidence_id": "JOW-" + hashlib.sha256(relative.encode("utf-8")).hexdigest()[:16].upper(),
            "path": relative,
            "size_bytes": path.stat().st_size,
            "media_type": media_type or "application/octet-stream",
            "sha256": sha256_file(path),
        })
    return {
        "schema_version": SCHEMA_VERSION,
        "algorithm": "sha256",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "raw_directory": raw_dir.as_posix(),
        "entries": entries,
    }


def write_manifest(root: Path, manifest_path: Path = DEFAULT_MANIFEST,
                   raw_dir: Path = DEFAULT_RAW) -> Path:
    root = root.resolve()
    (root / raw_dir).mkdir(parents=True, exist_ok=True)
    manifest = build_manifest(root, raw_dir)
    destination = root / manifest_path
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return destination


def verify_manifest(root: Path, manifest_path: Path = DEFAULT_MANIFEST,
                    raw_dir: Path = DEFAULT_RAW) -> list[str]:
    root = root.resolve()
    manifest_file = root / manifest_path
    try:
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read manifest: {exc}"]

    errors: list[str] = []
    if manifest.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported or missing schema_version")
    if manifest.get("algorithm") != "sha256":
        errors.append("manifest algorithm must be sha256")
    entries = manifest.get("entries")
    if not isinstance(entries, list):
        return errors + ["manifest entries must be a list"]

    seen: set[str] = set()
    recorded_paths: set[str] = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"entry {index}: expected object")
            continue
        relative = entry.get("path", "")
        if not isinstance(relative, str) or not relative:
            errors.append(f"entry {index}: path is required")
            continue
        candidate = (root / relative).resolve()
        if candidate == root or root not in candidate.parents:
            errors.append(f"entry {index}: path escapes repository root: {relative}")
            continue
        if relative in seen:
            errors.append(f"entry {index}: duplicate path: {relative}")
        seen.add(relative)
        recorded_paths.add(relative)
        if not candidate.is_file():
            errors.append(f"entry {index}: evidence file missing: {relative}")
            continue
        actual_size = candidate.stat().st_size
        if entry.get("size_bytes") != actual_size:
            errors.append(f"entry {index}: size mismatch: {relative}")
        actual_hash = sha256_file(candidate)
        if str(entry.get("sha256", "")).lower() != actual_hash:
            errors.append(f"entry {index}: SHA-256 mismatch: {relative}")

    try:
        current_paths = {
            path.relative_to(root).as_posix()
            for path in _raw_files(root, raw_dir)
        }
        for path in sorted(current_paths - recorded_paths):
            errors.append(f"unindexed raw evidence file: {path}")
        for path in sorted(recorded_paths - current_paths):
            errors.append(f"manifest path is outside raw evidence set: {path}")
    except ValueError as exc:
        errors.append(str(exc))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("index", "verify"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    args = parser.parse_args(argv)

    try:
        if args.command == "index":
            destination = write_manifest(args.root, args.manifest, args.raw_dir)
            manifest = json.loads(destination.read_text(encoding="utf-8"))
            print(f"INDEXED {len(manifest['entries'])} raw evidence file(s): {destination}")
            return 0
        errors = verify_manifest(args.root, args.manifest, args.raw_dir)
    except (OSError, ValueError) as exc:
        print(f"FAIL evidence locker: {exc}")
        return 1

    if errors:
        print("FAIL evidence locker")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS evidence locker: manifest and raw files match")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
