"""Runner for EXP-004 (Laboratory Four — T4 Atomic Decision-Blocks + Program D Prospective Trigger).

Modes:
  --mode dev     Validate dual references, budget compliance, and dev controls on D1-D3 only.
  --mode freeze  Write canonical frozen payloads_eval.json and SHA-256 MANIFEST.json before eval.
  --mode eval    Verify MANIFEST.json, execute 72 primary + 72 replay invocations on E1-E6,
                 grade against dual independent exact references, and write atomic hashed outputs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

EXP_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXP_DIR.parent.parent
sys.path.insert(0, str(EXP_DIR))

from arms import (  # noqa: E402
    build_flat_summary,
    canonical_bytes,
    compile_atomic_decision_blocks,
    query_decision_blocks_stage1,
    query_decision_blocks_stage2,
    query_flat_summary,
    query_topk_rag,
)
from instances import get_development_episodes, get_evaluation_episodes  # noqa: E402
from reference import compute_dual_references, evaluate_entries_forward  # noqa: E402


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _canonical_json_bytes(obj: Any) -> bytes:
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def run_episode_pass(episodes: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Run all 3 bounded arms x 2 stages across every query without touching reference answers.

    Returns (canonical_records, timing_records, always_rich_summary).
    canonical_records contains zero timestamps so replays must be byte-for-byte identical.
    """
    canonical_records: list[dict[str, Any]] = []
    timing_records: list[dict[str, Any]] = []
    always_rich_by_qid: dict[str, Any] = {}

    for ep in episodes:
        ep_id = ep["episode_id"]
        budget = int(ep["budget_bytes"])
        raw_bytes = canonical_bytes(ep["entries"])

        # Pre-query episode-level compaction for static working-memory arms (B_FLAT and T_DECISION_BLOCK)
        t_build_flat0 = time.perf_counter_ns()
        flat_compacted = build_flat_summary(ep)
        t_build_flat1 = time.perf_counter_ns()

        t_build_t0 = time.perf_counter_ns()
        t_compiled = compile_atomic_decision_blocks(ep)
        t_build_t1 = time.perf_counter_ns()

        assert flat_compacted["working_context_bytes"] <= budget
        assert t_compiled["working_context_bytes"] <= budget

        for q in ep["queries"]:
            qid = q["query_id"]

            # Generative full-log baseline (no alias_map, reads 100% of raw log)
            ar_dec = evaluate_entries_forward(ep["entries"], q, respect_authority=True, alias_map=None)
            always_rich_by_qid[qid] = {
                "episode_id": ep_id,
                "query_id": qid,
                "decision": ar_dec,
                "raw_log_bytes_read": raw_bytes,
            }

            # --- Arm 1: B_FLAT_SUMMARY (Stage 1 & Stage 2) ---
            t0 = time.perf_counter_ns()
            f_s1 = query_flat_summary(flat_compacted, q)
            t1 = time.perf_counter_ns()
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "B_FLAT_SUMMARY",
                    "stage": 1,
                    "budget_bytes": budget,
                    "working_context_bytes": f_s1["working_context_bytes"],
                    "external_recovery_bytes": 0,
                    "status": f_s1["status"],
                    "trigger_fired": False,
                    "decision": f_s1["decision"],
                    "retained_item_count": flat_compacted["retained_item_count"],
                    "dropped_non_noise_count": flat_compacted["dropped_non_noise_count"],
                }
            )
            timing_records.append(
                {
                    "query_id": qid,
                    "arm": "B_FLAT_SUMMARY",
                    "stage": 1,
                    "build_ns": t_build_flat1 - t_build_flat0,
                    "query_ns": t1 - t0,
                }
            )
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "B_FLAT_SUMMARY",
                    "stage": 2,
                    "budget_bytes": budget,
                    "working_context_bytes": f_s1["working_context_bytes"],
                    "external_recovery_bytes": 0,
                    "status": f_s1["status"],
                    "trigger_fired": False,
                    "recovery_invoked": False,
                    "decision": f_s1["decision"],
                }
            )
            timing_records.append({"query_id": qid, "arm": "B_FLAT_SUMMARY", "stage": 2, "query_ns": 0})

            # --- Arm 2: B_TOPK_RAG (Stage 1 & Stage 2) ---
            t0 = time.perf_counter_ns()
            r_s1 = query_topk_rag(ep, q)
            t1 = time.perf_counter_ns()
            assert r_s1["working_context_bytes"] <= budget
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "B_TOPK_RAG",
                    "stage": 1,
                    "budget_bytes": budget,
                    "working_context_bytes": r_s1["working_context_bytes"],
                    "external_recovery_bytes": 0,
                    "status": r_s1["status"],
                    "trigger_fired": False,
                    "decision": r_s1["decision"],
                    "retrieved_ids": r_s1["retrieved_ids"],
                }
            )
            timing_records.append({"query_id": qid, "arm": "B_TOPK_RAG", "stage": 1, "query_ns": t1 - t0})
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "B_TOPK_RAG",
                    "stage": 2,
                    "budget_bytes": budget,
                    "working_context_bytes": r_s1["working_context_bytes"],
                    "external_recovery_bytes": 0,
                    "status": r_s1["status"],
                    "trigger_fired": False,
                    "recovery_invoked": False,
                    "decision": r_s1["decision"],
                }
            )
            timing_records.append({"query_id": qid, "arm": "B_TOPK_RAG", "stage": 2, "query_ns": 0})

            # --- Arm 3: T_DECISION_BLOCK (Stage 1 prospective trigger & Stage 2 targeted recovery) ---
            t0 = time.perf_counter_ns()
            t_s1 = query_decision_blocks_stage1(t_compiled, q)
            t1 = time.perf_counter_ns()
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "T_DECISION_BLOCK",
                    "stage": 1,
                    "budget_bytes": budget,
                    "working_context_bytes": t_s1["working_context_bytes"],
                    "external_recovery_bytes": 0,
                    "status": t_s1["status"],
                    "trigger_fired": t_s1["trigger_fired"],
                    "trigger_reasons": t_s1["trigger_reasons"],
                    "decision": t_s1["decision"],
                    "retained_block_count": t_compiled["retained_block_count"],
                    "evicted_block_count": t_compiled["evicted_block_count"],
                    "omission_ledger": t_compiled["working_memory"]["omission_ledger"],
                }
            )
            timing_records.append(
                {
                    "query_id": qid,
                    "arm": "T_DECISION_BLOCK",
                    "stage": 1,
                    "build_ns": t_build_t1 - t_build_t0,
                    "query_ns": t1 - t0,
                }
            )

            t0 = time.perf_counter_ns()
            t_s2 = query_decision_blocks_stage2(t_compiled, t_s1, q)
            t1 = time.perf_counter_ns()
            canonical_records.append(
                {
                    "episode_id": ep_id,
                    "query_id": qid,
                    "arm": "T_DECISION_BLOCK",
                    "stage": 2,
                    "budget_bytes": budget,
                    "working_context_bytes": t_s2["working_context_bytes"],
                    "external_recovery_bytes": t_s2["external_recovery_bytes"],
                    "status": t_s2["status"],
                    "trigger_fired": t_s2["trigger_fired"],
                    "recovery_invoked": t_s2["recovery_invoked"],
                    "decision": t_s2["decision"],
                }
            )
            timing_records.append({"query_id": qid, "arm": "T_DECISION_BLOCK", "stage": 2, "query_ns": t1 - t0})

    return canonical_records, timing_records, always_rich_by_qid


def grade_records(
    episodes: list[dict[str, Any]],
    canonical_records: list[dict[str, Any]],
    refs: dict[str, Any],
    always_rich: dict[str, Any],
) -> dict[str, Any]:
    """Grade all sealed bounded-arm outputs against verified dual references."""
    by_q: dict[str, dict[tuple[str, int], dict[str, Any]]] = {}
    for rec in canonical_records:
        by_q.setdefault(rec["query_id"], {})[(rec["arm"], rec["stage"])] = rec

    arm_totals: dict[str, dict[str, int]] = {
        arm: {
            "total_queries": 0,
            "correct_final": 0,
            "silent_wrong_decision": 0,
            "triggered_and_recovered": 0,
            "total_working_bytes": 0,
            "total_recovery_bytes": 0,
        }
        for arm in ("B_FLAT_SUMMARY", "B_TOPK_RAG", "T_DECISION_BLOCK")
    }
    always_rich_totals = {"total_queries": 0, "correct": 0, "wrong": 0, "total_raw_bytes_read": 0}
    trigger_confusion = {
        "true_positive": 0,
        "true_negative": 0,
        "missed_trigger_fn": 0,
        "false_alarm_fp": 0,
    }
    query_grades: list[dict[str, Any]] = []

    for ep in episodes:
        ep_id = ep["episode_id"]
        # Re-compile T only to evaluate counterfactual direct answer when trigger fired (purely for FP/TP audit!)
        t_compiled_audit = compile_atomic_decision_blocks(ep)
        from arms import _eval_decision_blocks

        for q in ep["queries"]:
            qid = q["query_id"]
            exact_dec = refs[ep_id]["queries"][qid]["exact_decision"]
            q_recs = by_q[qid]

            ar = always_rich[qid]
            ar_ok = ar["decision"] == exact_dec
            always_rich_totals["total_queries"] += 1
            always_rich_totals["correct" if ar_ok else "wrong"] += 1
            always_rich_totals["total_raw_bytes_read"] += ar["raw_log_bytes_read"]

            per_arm_res: dict[str, Any] = {}
            for arm in ("B_FLAT_SUMMARY", "B_TOPK_RAG", "T_DECISION_BLOCK"):
                s1 = q_recs[(arm, 1)]
                s2 = q_recs[(arm, 2)]
                ok = s2["decision"] == exact_dec
                arm_totals[arm]["total_queries"] += 1
                arm_totals[arm]["total_working_bytes"] += s2["working_context_bytes"]
                arm_totals[arm]["total_recovery_bytes"] += s2["external_recovery_bytes"]

                if ok:
                    arm_totals[arm]["correct_final"] += 1
                    if s1["trigger_fired"]:
                        arm_totals[arm]["triggered_and_recovered"] += 1
                        verdict = "WARRANTED_TRIGGER_AND_RECOVERED"
                    else:
                        verdict = "CORRECT_DIRECT"
                else:
                    arm_totals[arm]["silent_wrong_decision"] += 1
                    verdict = "SILENT_WRONG_DECISION"

                per_arm_res[arm] = {
                    "stage1_status": s1["status"],
                    "trigger_fired": s1["trigger_fired"],
                    "final_decision": s2["decision"],
                    "verdict": verdict,
                    "working_context_bytes": s2["working_context_bytes"],
                    "external_recovery_bytes": s2["external_recovery_bytes"],
                }

            # Program D prospective trigger confusion for T_DECISION_BLOCK:
            # Would answering directly from Stage 1 retained blocks (ignoring trigger) have been WRONG?
            t_s1 = q_recs[("T_DECISION_BLOCK", 1)]
            counterfactual_direct = _eval_decision_blocks(t_compiled_audit["working_memory"]["blocks"], q)
            reopen_needed = counterfactual_direct != exact_dec
            trig_fired = t_s1["trigger_fired"]

            if trig_fired and reopen_needed:
                trig_class = "true_positive"
            elif (not trig_fired) and (not reopen_needed):
                trig_class = "true_negative"
            elif (not trig_fired) and reopen_needed:
                trig_class = "missed_trigger_fn"
            else:
                trig_class = "false_alarm_fp"
            trigger_confusion[trig_class] += 1

            query_grades.append(
                {
                    "episode_id": ep_id,
                    "topology_class": ep["topology_class"],
                    "query_id": qid,
                    "budget_bytes": ep["budget_bytes"],
                    "raw_log_bytes": refs[ep_id]["raw_log_bytes"],
                    "exact_decision": exact_dec,
                    "always_rich_correct": ar_ok,
                    "T_trigger_classification": trig_class,
                    "arms": per_arm_res,
                }
            )

    return {
        "episode_count": len(episodes),
        "query_count": len(query_grades),
        "arm_totals": arm_totals,
        "always_rich_baseline": always_rich_totals,
        "program_d_trigger_confusion": trigger_confusion,
        "queries": query_grades,
    }


def mode_dev() -> None:
    dev_eps = get_development_episodes()
    refs = compute_dual_references(dev_eps)
    recs, _, ar = run_episode_pass(dev_eps)
    replay, _, _ = run_episode_pass(dev_eps)
    assert _canonical_json_bytes(recs) == _canonical_json_bytes(replay), "Dev replay mismatch!"
    grades = grade_records(dev_eps, recs, refs, ar)

    by_qid = {q["query_id"]: q for q in grades["queries"]}
    # Verify D1 (uncoupled positive control)
    assert by_qid["D1-Q1"]["arms"]["T_DECISION_BLOCK"]["verdict"] == "CORRECT_DIRECT"
    assert by_qid["D1-Q1"]["arms"]["B_FLAT_SUMMARY"]["verdict"] == "CORRECT_DIRECT"
    assert by_qid["D1-Q1"]["arms"]["B_TOPK_RAG"]["verdict"] == "CORRECT_DIRECT"
    # Verify D2 (coupled exception split control)
    assert by_qid["D2-Q1"]["arms"]["T_DECISION_BLOCK"]["verdict"] == "CORRECT_DIRECT"
    assert by_qid["D2-Q1"]["arms"]["B_FLAT_SUMMARY"]["verdict"] == "SILENT_WRONG_DECISION"
    # Verify D3 (eviction + prospective trigger control)
    assert by_qid["D3-Q1"]["arms"]["T_DECISION_BLOCK"]["trigger_fired"] is True
    assert by_qid["D3-Q1"]["arms"]["T_DECISION_BLOCK"]["verdict"] == "WARRANTED_TRIGGER_AND_RECOVERED"
    assert by_qid["D3-Q2"]["arms"]["T_DECISION_BLOCK"]["trigger_fired"] is False
    assert by_qid["D3-Q2"]["arms"]["T_DECISION_BLOCK"]["verdict"] == "CORRECT_DIRECT"

    print("DEV_VALIDATION_PASS: D1-D3 dual references, budget caps, controls, and byte-identical replay verified.")
    print(json.dumps(grades["arm_totals"], indent=2))
    print(json.dumps(grades["program_d_trigger_confusion"], indent=2))


def mode_freeze() -> None:
    eval_eps = get_evaluation_episodes()
    payload_path = EXP_DIR / "payloads_eval.json"
    _atomic_write_bytes(payload_path, _canonical_json_bytes(eval_eps))

    tracked_files = [
        EXP_DIR / "instances.py",
        EXP_DIR / "reference.py",
        EXP_DIR / "arms.py",
        EXP_DIR / "run.py",
        EXP_DIR.parent / "exp004_verify_run.py",
        payload_path,
    ]
    total_queries = sum(len(e["queries"]) for e in eval_eps)
    manifest = {
        "experiment_id": "EXP-004",
        "freeze_date": "2026-12-16",
        "python_version": sys.version.split()[0],
        "evaluation_episode_ids": [e["episode_id"] for e in eval_eps],
        "evaluation_query_count": total_queries,
        "expected_primary_invocations": total_queries * 6,
        "expected_replay_invocations": total_queries * 6,
        "files": {
            str(p.relative_to(REPO_ROOT)): {
                "sha256": _sha256_file(p),
                "bytes": p.stat().st_size,
            }
            for p in tracked_files
        },
    }
    manifest_path = EXP_DIR / "MANIFEST.json"
    _atomic_write_bytes(manifest_path, _canonical_json_bytes(manifest))
    print(f"FREEZE_MANIFEST_WRITTEN: {manifest_path}")
    print(json.dumps(manifest, indent=2))


def mode_eval() -> None:
    manifest_path = EXP_DIR / "MANIFEST.json"
    if not manifest_path.exists():
        raise RuntimeError("MANIFEST.json missing; run --mode freeze first.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    preflight_checks: dict[str, Any] = {}
    for rel_path, expected in manifest["files"].items():
        full = REPO_ROOT / rel_path
        actual_sha = _sha256_file(full)
        actual_bytes = full.stat().st_size
        ok = actual_sha == expected["sha256"] and actual_bytes == expected["bytes"]
        preflight_checks[rel_path] = {
            "expected_sha256": expected["sha256"],
            "actual_sha256": actual_sha,
            "expected_bytes": expected["bytes"],
            "actual_bytes": actual_bytes,
            "match": ok,
        }
        if not ok:
            raise RuntimeError(f"PREFLIGHT_MISMATCH on {rel_path}: {preflight_checks[rel_path]}")

    eval_eps = json.loads((EXP_DIR / "payloads_eval.json").read_text(encoding="utf-8"))

    # Pass 1 (Primary) & Pass 2 (Independent deterministic replay) sealed BEFORE reference grading
    primary_records, primary_timing, always_rich = run_episode_pass(eval_eps)
    replay_records, replay_timing, _ = run_episode_pass(eval_eps)

    primary_bytes = _canonical_json_bytes(primary_records)
    replay_bytes = _canonical_json_bytes(replay_records)
    byte_identical = primary_bytes == replay_bytes

    references = compute_dual_references(eval_eps)
    grades = grade_records(eval_eps, primary_records, references, always_rich)

    out_dir = EXP_DIR / "run01"
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs: dict[str, bytes] = {
        "PREFLIGHT.json": _canonical_json_bytes(
            {
                "experiment_id": "EXP-004",
                "manifest_sha256": _sha256_file(manifest_path),
                "all_files_matched": True,
                "files": preflight_checks,
            }
        ),
        "PRIMARY_CANONICAL.json": primary_bytes,
        "REPLAY_CANONICAL.json": replay_bytes,
        "REFERENCES.json": _canonical_json_bytes(references),
        "GRADES.json": _canonical_json_bytes(grades),
        "TIMING.json": _canonical_json_bytes(
            {
                "primary_timing": primary_timing,
                "replay_timing": replay_timing,
            }
        ),
        "REPRODUCTION.json": _canonical_json_bytes(
            {
                "primary_record_count": len(primary_records),
                "replay_record_count": len(replay_records),
                "expected_record_count": manifest["expected_primary_invocations"],
                "primary_sha256": _sha256_bytes(primary_bytes),
                "replay_sha256": _sha256_bytes(replay_bytes),
                "byte_identical_replay": byte_identical,
            }
        ),
    }

    for fname, raw in outputs.items():
        _atomic_write_bytes(out_dir / fname, raw)

    artifact_hashes = {
        fname: {
            "sha256": _sha256_file(out_dir / fname),
            "bytes": (out_dir / fname).stat().st_size,
        }
        for fname in sorted(outputs.keys())
    }
    _atomic_write_bytes(out_dir / "ARTIFACT_HASHES.json", _canonical_json_bytes(artifact_hashes))

    print(
        f"EVAL_RUN_COMPLETE: primary={len(primary_records)} replay={len(replay_records)} "
        f"byte_identical={byte_identical}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-004 runner")
    parser.add_argument("--mode", choices=["dev", "freeze", "eval"], required=True)
    args = parser.parse_args()
    if args.mode == "dev":
        mode_dev()
    elif args.mode == "freeze":
        mode_freeze()
    elif args.mode == "eval":
        mode_eval()


if __name__ == "__main__":
    main()
