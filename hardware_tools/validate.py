"""Validate evidence registers and read-only firmware backup manifests.

This module validates documentation metadata only. It does not probe hardware,
communicate with flash devices, or authorize electrical connections.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

STATUSES = {"OBSERVED", "IDENTIFIED", "INFERRED", "EXPECTED", "UNKNOWN", "VERIFIED"}
COMPONENT_FIELDS = {
    "component_id", "domain", "description", "quantity", "status",
    "marking_or_value", "evidence_id", "evidence_location", "notes",
}
SIGNAL_FIELDS = {
    "signal_id", "connector_id", "pin_or_pad", "signal_name", "status",
    "direction", "voltage_domain", "measured_min_v", "measured_max_v",
    "ownership", "evidence_id", "method", "notes",
}


def _read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError(f"{path}: missing CSV header")
        missing = required - set(reader.fieldnames)
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(sorted(missing))}")
        return list(reader)


def validate_component_register(path: str | Path) -> list[str]:
    rows = _read_csv(Path(path), COMPONENT_FIELDS)
    errors: list[str] = []
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        cid = row["component_id"].strip()
        if not cid or cid in seen:
            errors.append(f"line {line}: empty or duplicate component_id {cid!r}")
        seen.add(cid)
        status = row["status"].strip()
        if status not in STATUSES:
            errors.append(f"line {line}: invalid status {status!r}")
        if not row["evidence_id"].strip():
            errors.append(f"line {line}: evidence_id is required (use a request ID for unknowns)")
        if status == "VERIFIED":
            loc = row["evidence_location"].strip()
            if not loc or loc.lower() in {"unknown", "not acquired", "none"}:
                errors.append(f"line {line}: VERIFIED requires an evidence_location")
        qty = row["quantity"].strip()
        if qty and qty != "UNKNOWN":
            try:
                if int(qty) < 0:
                    raise ValueError
            except ValueError:
                errors.append(f"line {line}: quantity must be a non-negative integer or UNKNOWN")
    return errors


def validate_signal_register(path: str | Path) -> list[str]:
    rows = _read_csv(Path(path), SIGNAL_FIELDS)
    errors: list[str] = []
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        sid = row["signal_id"].strip()
        if not sid or sid in seen:
            errors.append(f"line {line}: empty or duplicate signal_id {sid!r}")
        seen.add(sid)
        status = row["status"].strip()
        if status not in STATUSES:
            errors.append(f"line {line}: invalid status {status!r}")
        if status != "UNKNOWN" and row["evidence_id"].strip().lower() in {"", "none"}:
            errors.append(f"line {line}: non-UNKNOWN signal requires evidence_id")
        if status in {"IDENTIFIED", "VERIFIED"}:
            for field in ("signal_name", "direction", "voltage_domain", "ownership", "method"):
                if row[field].strip().upper() in {"", "UNKNOWN", "NONE"}:
                    errors.append(f"line {line}: {status} signal requires {field}")
    return errors


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_backup_manifest(manifest_path: str | Path, root: str | Path) -> list[str]:
    manifest_path = Path(manifest_path)
    root = Path(root).resolve()
    errors: list[str] = []
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read manifest: {exc}"]
    if manifest.get("schema_version") != 1:
        errors.append("unsupported or missing schema_version")
    if manifest.get("policy", {}).get("writes_permitted") is not False:
        errors.append("manifest must explicitly set writes_permitted=false")
    if manifest.get("policy", {}).get("erase_permitted") is not False:
        errors.append("manifest must explicitly set erase_permitted=false")
    for index, item in enumerate(manifest.get("acquisitions", [])):
        rel = item.get("file", "")
        expected = item.get("sha256", "")
        candidate = (root / rel).resolve()
        if not rel or root not in candidate.parents:
            errors.append(f"acquisition {index}: file path missing or escapes root")
            continue
        if not candidate.is_file():
            errors.append(f"acquisition {index}: file not found: {rel}")
            continue
        actual = sha256_file(candidate)
        if actual.lower() != str(expected).lower():
            errors.append(f"acquisition {index}: SHA-256 mismatch for {rel}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    args = parser.parse_args(argv)
    root = Path(args.root)
    checks = [
        ("component register", validate_component_register(root / "hardware/inventory/component-register.csv")),
        ("signal register", validate_signal_register(root / "hardware/electrical/signal-register.csv")),
        ("backup manifest", verify_backup_manifest(root / "firmware/backup-manifest.json", root)),
    ]
    failed = False
    for name, errors in checks:
        if errors:
            failed = True
            print(f"FAIL {name}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
