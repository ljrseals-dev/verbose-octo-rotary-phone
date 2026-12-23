from __future__ import annotations

import json
from pathlib import Path

from hardware_tools.evidence import verify_manifest, write_manifest


def test_index_and_verify_raw_evidence(tmp_path: Path):
    raw = tmp_path / "evidence" / "raw" / "photos"
    raw.mkdir(parents=True)
    source = raw / "board.jpg"
    source.write_bytes(b"original-photo-bytes")

    manifest = write_manifest(tmp_path)
    data = json.loads(manifest.read_text(encoding="utf-8"))

    assert len(data["entries"]) == 1
    assert data["entries"][0]["path"] == "evidence/raw/photos/board.jpg"
    assert len(data["entries"][0]["sha256"]) == 64
    assert verify_manifest(tmp_path) == []


def test_verification_detects_modified_file(tmp_path: Path):
    raw = tmp_path / "evidence" / "raw"
    raw.mkdir(parents=True)
    source = raw / "board.bin"
    source.write_bytes(b"original")
    write_manifest(tmp_path)

    source.write_bytes(b"changed")

    errors = verify_manifest(tmp_path)
    assert any("SHA-256 mismatch" in error for error in errors)
    assert any("size mismatch" in error for error in errors)


def test_verification_detects_unindexed_file(tmp_path: Path):
    raw = tmp_path / "evidence" / "raw"
    raw.mkdir(parents=True)
    (raw / "first.bin").write_bytes(b"first")
    write_manifest(tmp_path)
    (raw / "second.bin").write_bytes(b"second")

    errors = verify_manifest(tmp_path)
    assert any("unindexed raw evidence file" in error for error in errors)


def test_verification_rejects_path_traversal(tmp_path: Path):
    (tmp_path / "evidence").mkdir()
    manifest = {
        "schema_version": 1,
        "algorithm": "sha256",
        "entries": [{
            "evidence_id": "JOW-ATTACK",
            "path": "../outside.bin",
            "size_bytes": 0,
            "sha256": "0" * 64,
        }],
    }
    (tmp_path / "evidence" / "manifest.json").write_text(
        json.dumps(manifest), encoding="utf-8"
    )

    errors = verify_manifest(tmp_path)
    assert any("path escapes repository root" in error for error in errors)
