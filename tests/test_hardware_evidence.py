import csv
import hashlib
import json

from hardware_tools.validate import (
    validate_component_register,
    validate_signal_register,
    verify_backup_manifest,
)


def test_current_component_register_is_valid():
    assert validate_component_register("hardware/inventory/component-register.csv") == []


def test_current_signal_register_keeps_unknown_signal_unassigned():
    assert validate_signal_register("hardware/electrical/signal-register.csv") == []


def test_verified_component_requires_evidence_location(tmp_path):
    path = tmp_path / "components.csv"
    path.write_text(
        "component_id,domain,description,quantity,status,marking_or_value,evidence_id,evidence_location,notes\n"
        "X,power,rail,1,VERIFIED,12V,E-1,UNKNOWN,not measured\n",
        encoding="utf-8",
    )
    assert any("VERIFIED requires" in error for error in validate_component_register(path))


def test_manifest_verifies_hash_and_rejects_path_escape(tmp_path):
    payload = tmp_path / "dump.bin"
    payload.write_bytes(b"read-only fixture")
    digest = hashlib.sha256(payload.read_bytes()).hexdigest()
    manifest = {
        "schema_version": 1,
        "policy": {"writes_permitted": False, "erase_permitted": False},
        "acquisitions": [{"file": "dump.bin", "sha256": digest}],
    }
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert verify_backup_manifest(path, tmp_path) == []
    manifest["acquisitions"].append({"file": "../outside.bin", "sha256": "0" * 64})
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert any("escapes root" in e for e in verify_backup_manifest(path, tmp_path))


def test_manifest_rejects_hash_mismatch(tmp_path):
    (tmp_path / "dump.bin").write_bytes(b"wrong bytes")
    manifest = {
        "schema_version": 1,
        "policy": {"writes_permitted": False, "erase_permitted": False},
        "acquisitions": [{"file": "dump.bin", "sha256": "0" * 64}],
    }
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert any("SHA-256 mismatch" in e for e in verify_backup_manifest(path, tmp_path))
