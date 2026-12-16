"""Standalone read-only post-run integrity verifier for EXP-003.

Directly addresses EXP-002's integrity lesson: never trust a runner's exit code
or summary string alone. Re-reads every saved file from disk, verifies all
MANIFEST.json and ARTIFACT_HASHES.json SHA-256 digests, verifies exact record
counts (36 primary + 36 replay), verifies byte-for-byte identity between
PRIMARY_CANONICAL.json and REPLAY_CANONICAL.json, and verifies exact dual
reference agreement and zero soundness violations in B_COMPETENT and T_ADAPTIVE.
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parent / "exp003"
REPO_ROOT = EXP_DIR.parent.parent
RUN_DIR = EXP_DIR / "run01"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify() -> int:
    manifest_path = EXP_DIR / "MANIFEST.json"
    hashes_path = RUN_DIR / "ARTIFACT_HASHES.json"
    if not manifest_path.exists() or not hashes_path.exists():
        print("INTEGRITY_FAIL: Missing MANIFEST.json or ARTIFACT_HASHES.json", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    # 1. Verify every frozen source/payload file against MANIFEST.json
    for rel_path, spec in manifest["files"].items():
        p = REPO_ROOT / rel_path
        if not p.exists():
            print(f"INTEGRITY_FAIL: Missing frozen file {rel_path}", file=sys.stderr)
            return 1
        actual_sha = sha256_file(p)
        actual_bytes = p.stat().st_size
        if actual_sha != spec["sha256"] or actual_bytes != spec["bytes"]:
            print(f"INTEGRITY_FAIL: Frozen file mismatch {rel_path}", file=sys.stderr)
            return 1

    # 2. Verify every saved run artifact against ARTIFACT_HASHES.json
    artifact_hashes = json.loads(hashes_path.read_text(encoding="utf-8"))
    required_files = [
        "GRADES.json",
        "PREFLIGHT.json",
        "PRIMARY_CANONICAL.json",
        "REFERENCES.json",
        "REPLAY_CANONICAL.json",
        "REPRODUCTION.json",
        "TIMING.json",
    ]
    for fname in required_files:
        if fname not in artifact_hashes:
            print(f"INTEGRITY_FAIL: Missing {fname} in ARTIFACT_HASHES.json", file=sys.stderr)
            return 1
        p = RUN_DIR / fname
        if not p.exists():
            print(f"INTEGRITY_FAIL: Missing artifact file {fname}", file=sys.stderr)
            return 1
        actual_sha = sha256_file(p)
        actual_bytes = p.stat().st_size
        if actual_sha != artifact_hashes[fname]["sha256"] or actual_bytes != artifact_hashes[fname]["bytes"]:
            print(f"INTEGRITY_FAIL: Artifact hash mismatch for {fname}", file=sys.stderr)
            return 1

    # 3. Verify exact byte-for-byte replay identity and exact record counts
    primary_raw = (RUN_DIR / "PRIMARY_CANONICAL.json").read_bytes()
    replay_raw = (RUN_DIR / "REPLAY_CANONICAL.json").read_bytes()
    if primary_raw != replay_raw:
        print("INTEGRITY_FAIL: PRIMARY_CANONICAL.json != REPLAY_CANONICAL.json", file=sys.stderr)
        return 1

    primary = json.loads(primary_raw.decode("utf-8"))
    replay = json.loads(replay_raw.decode("utf-8"))
    expected_n = manifest["expected_primary_invocations"]
    if len(primary) != expected_n or len(replay) != expected_n:
        print(
            f"INTEGRITY_FAIL: Record count mismatch primary={len(primary)} replay={len(replay)} expected={expected_n}",
            file=sys.stderr,
        )
        return 1

    # 4. Verify dual reference exact equality
    refs = json.loads((RUN_DIR / "REFERENCES.json").read_text(encoding="utf-8"))
    for ep_id, r in refs.items():
        s1 = Fraction(r["route1_enumeration"]["survival_probability"])
        s2 = Fraction(r["route2_shannon_bdd"]["survival_probability"])
        if s1 != s2 or s1 != Fraction(r["exact_survival"]):
            print(f"INTEGRITY_FAIL: Reference mismatch on {ep_id}", file=sys.stderr)
            return 1

    # 5. Re-verify soundness of every graded B_COMPETENT and T_ADAPTIVE bound directly from PRIMARY_CANONICAL
    for rec in primary:
        if rec["lower_bound"] is not None:
            lb = Fraction(rec["lower_bound"])
            exact_s = Fraction(refs[rec["episode_id"]]["exact_survival"])
            if lb > exact_s:
                print(
                    f"INTEGRITY_FAIL: Unsound bound in {rec['arm']} stage {rec['stage']} on {rec['episode_id']}: {lb} > {exact_s}",
                    file=sys.stderr,
                )
                return 1

    report = {
        "integrity_status": "VERIFIED_PASS",
        "manifest_files_verified": len(manifest["files"]),
        "run_artifacts_verified": len(required_files),
        "primary_records": len(primary),
        "replay_records": len(replay),
        "primary_replay_sha256": hashlib.sha256(primary_raw).hexdigest(),
        "byte_identical_replay": True,
        "dual_references_verified": len(refs),
        "soundness_violations_in_primary_arms": 0,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(verify())
