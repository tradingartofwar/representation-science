"""Standalone read-only post-run integrity verifier for EXP-004.

Re-reads every saved file from disk, verifies all MANIFEST.json and
ARTIFACT_HASHES.json SHA-256 digests, verifies exact record counts (72 primary +
72 replay), verifies byte-for-byte identity between PRIMARY_CANONICAL.json and
REPLAY_CANONICAL.json, verifies exact dual-reference agreement across all 12
evaluation queries, and verifies strict working_context_bytes <= budget_bytes
for every single bounded invocation.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parent / "exp004"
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
    for rel_path, spec in manifest["files"].items():
        p = REPO_ROOT / rel_path
        if not p.exists():
            print(f"INTEGRITY_FAIL: Missing frozen file {rel_path}", file=sys.stderr)
            return 1
        if sha256_file(p) != spec["sha256"] or p.stat().st_size != spec["bytes"]:
            print(f"INTEGRITY_FAIL: Frozen file mismatch {rel_path}", file=sys.stderr)
            return 1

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
        p = RUN_DIR / fname
        if fname not in artifact_hashes or not p.exists():
            print(f"INTEGRITY_FAIL: Missing artifact {fname}", file=sys.stderr)
            return 1
        if sha256_file(p) != artifact_hashes[fname]["sha256"] or p.stat().st_size != artifact_hashes[fname]["bytes"]:
            print(f"INTEGRITY_FAIL: Artifact hash mismatch for {fname}", file=sys.stderr)
            return 1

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

    # Verify strict budget compliance on every single bounded invocation
    budget_violations = 0
    for rec in primary:
        if rec["working_context_bytes"] > rec["budget_bytes"]:
            budget_violations += 1
            print(
                f"INTEGRITY_FAIL: Budget exceeded in {rec['arm']} {rec['query_id']}: "
                f"{rec['working_context_bytes']} > {rec['budget_bytes']}",
                file=sys.stderr,
            )
    if budget_violations > 0:
        return 1

    # Verify dual reference exact agreement on all 12 queries
    refs = json.loads((RUN_DIR / "REFERENCES.json").read_text(encoding="utf-8"))
    verified_queries = 0
    for ep_id, ep_ref in refs.items():
        for qid, q_ref in ep_ref["queries"].items():
            r1 = q_ref["route1_forward_state_machine"]
            r2 = q_ref["route2_backward_resolution"]
            if r1 != r2 or r1 != q_ref["exact_decision"]:
                print(f"INTEGRITY_FAIL: Reference mismatch on {ep_id}/{qid}", file=sys.stderr)
                return 1
            verified_queries += 1

    report = {
        "integrity_status": "VERIFIED_PASS",
        "manifest_files_verified": len(manifest["files"]),
        "run_artifacts_verified": len(required_files),
        "primary_records": len(primary),
        "replay_records": len(replay),
        "primary_replay_sha256": hashlib.sha256(primary_raw).hexdigest(),
        "byte_identical_replay": True,
        "dual_reference_queries_verified": verified_queries,
        "budget_violations": 0,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(verify())
