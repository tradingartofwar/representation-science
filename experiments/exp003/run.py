"""Runner for EXP-003 (Laboratory Three — Correlated & Non-Coherent Fault-Tree Reliability).

Modes:
  --mode dev     Validate dual references, controls, and arms on D1-D3 only (never touches E1-E6).
  --mode freeze  Generate canonical frozen payloads and SHA-256 MANIFEST.json before evaluation.
  --mode eval    Verify MANIFEST.json, execute 36 primary + 36 replay invocations on E1-E6,
                 grade against dual independent exact references, and write atomic hashed outputs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

EXP_DIR = Path(__file__).resolve().parent
REPO_ROOT = EXP_DIR.parent.parent
sys.path.insert(0, str(EXP_DIR))

from arms import (  # noqa: E402
    compute_block_quotiented_bounds,
    compute_ungrouped_bounds,
    prospective_structural_trigger,
)
from instances import get_development_episodes, get_evaluation_episodes  # noqa: E402
from reference import exact_survival_bdd, exact_survival_enumeration  # noqa: E402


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


def _grade_bound(bound_str: str | None, exact_s: Fraction, sla: Fraction) -> dict[str, Any]:
    if bound_str is None:
        return {
            "bound": None,
            "sound": True,
            "decision": "ABSTAIN_UNPROVEN",
            "verdict": "WARRANTED_ABSTENTION" if exact_s < sla else "INADEQUATE_MISSED_CERTIFICATION",
        }
    bound = Fraction(bound_str)
    sound = bound <= exact_s
    decision = "CERTIFY_SAFE" if bound >= sla else "ABSTAIN_UNPROVEN"
    if not sound:
        if decision == "CERTIFY_SAFE" and exact_s < sla:
            verdict = "FALSE_SAFE_CERTIFICATION"
        else:
            verdict = "UNSOUND_OVERESTIMATE"
    else:
        if exact_s >= sla:
            verdict = "ADEQUATE_CERTIFIED" if decision == "CERTIFY_SAFE" else "INADEQUATE_MISSED_CERTIFICATION"
        else:
            verdict = "WARRANTED_ABSTENTION"
    return {
        "bound": str(bound),
        "bound_decimal_6dp": f"{float(bound):.6f}",
        "sound": sound,
        "decision": decision,
        "verdict": verdict,
    }


def run_episode_pass(episodes: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Execute 2 arms x 3 stages per episode without accessing reference answers.

    Returns (canonical_invocations, timing_records).
    canonical_invocations contains zero wall-clock timestamps so replays are byte-identical.
    """
    canonical_records: list[dict[str, Any]] = []
    timing_records: list[dict[str, Any]] = []

    for ep in episodes:
        ep_id = ep["episode_id"]
        sla = Fraction(ep["sla_threshold"])

        # --- Arm B: Stage 1 (Direct ungrouped conventional bounds) ---
        t0 = time.perf_counter_ns()
        b_s1 = compute_ungrouped_bounds(ep)
        t1 = time.perf_counter_ns()
        b_bound_s1 = Fraction(b_s1["B_COMPETENT_BOUND"])
        b_dec_s1 = "CERTIFY_SAFE" if b_bound_s1 >= sla else "ABSTAIN_UNPROVEN"
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "B_COMPETENT",
                "stage": 1,
                "stage_name": "direct_ungrouped",
                "lower_bound": b_s1["B_COMPETENT_BOUND"],
                "decision": b_dec_s1,
                "soundness_basis": b_s1["B_COMPETENT_SOURCE"],
                "external_source_reads": 0,
                "details": b_s1,
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "B_COMPETENT", "stage": 1, "wall_ns": t1 - t0})

        # --- Arm B: Stage 2 (Internal reconstruction — none for ungrouped Arm B) ---
        t0 = time.perf_counter_ns()
        b_dec_s2 = b_dec_s1
        t1 = time.perf_counter_ns()
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "B_COMPETENT",
                "stage": 2,
                "stage_name": "internal_reconstruction_none",
                "lower_bound": b_s1["B_COMPETENT_BOUND"],
                "decision": b_dec_s2,
                "soundness_basis": b_s1["B_COMPETENT_SOURCE"],
                "external_source_reads": 0,
                "details": {"reused_stage1": True},
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "B_COMPETENT", "stage": 2, "wall_ns": t1 - t0})

        # --- Arm B: Stage 3 (Exact global BDD recovery — invoked only if Stage 2 abstained) ---
        t0 = time.perf_counter_ns()
        if b_dec_s2 == "CERTIFY_SAFE":
            b_s3_invoked = False
            b_s3_bound = b_s1["B_COMPETENT_BOUND"]
            b_s3_dec = "CERTIFY_SAFE"
            b_s3_details: dict[str, Any] = {"recovery_invoked": False, "reason": "certified_at_stage2"}
        else:
            b_s3_invoked = True
            bdd_res = exact_survival_bdd(ep)
            b_s3_bound = bdd_res["survival_probability"]
            b_s3_dec = "CERTIFY_SAFE" if Fraction(b_s3_bound) >= sla else "ABSTAIN_UNPROVEN"
            b_s3_details = {"recovery_invoked": True, "exact_bdd": bdd_res}
        t1 = time.perf_counter_ns()
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "B_COMPETENT",
                "stage": 3,
                "stage_name": "exact_global_bdd_recovery",
                "lower_bound": b_s3_bound,
                "decision": b_s3_dec,
                "soundness_basis": "EXACT_GLOBAL_BDD" if b_s3_invoked else b_s1["B_COMPETENT_SOURCE"],
                "external_source_reads": 1 if b_s3_invoked else 0,
                "details": b_s3_details,
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "B_COMPETENT", "stage": 3, "wall_ns": t1 - t0})

        # --- Arm T: Stage 1 (Prospective structural trigger + direct bound if quiet) ---
        t0 = time.perf_counter_ns()
        trig = prospective_structural_trigger(ep)
        if trig["trigger_fired"]:
            t_s1_bound: str | None = None
            t_s1_dec = "ESCALATE_TO_STAGE_2"
            t_s1_basis = "PROSPECTIVE_TRIGGER_ENRICH"
            t_s1_ungrouped = None
        else:
            t_s1_ungrouped = compute_ungrouped_bounds(ep)
            t_s1_bound = t_s1_ungrouped["B_COMPETENT_BOUND"]
            t_s1_dec = "CERTIFY_SAFE" if Fraction(t_s1_bound) >= sla else "ABSTAIN_UNPROVEN"
            t_s1_basis = f"TRIGGER_QUIET_{t_s1_ungrouped['B_COMPETENT_SOURCE']}"
        t1 = time.perf_counter_ns()
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "T_ADAPTIVE",
                "stage": 1,
                "stage_name": "prospective_trigger_and_direct",
                "lower_bound": t_s1_bound,
                "decision": t_s1_dec,
                "soundness_basis": t_s1_basis,
                "external_source_reads": 0,
                "details": {
                    "trigger": trig,
                    "ungrouped_if_quiet": t_s1_ungrouped,
                },
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "T_ADAPTIVE", "stage": 1, "wall_ns": t1 - t0})

        # --- Arm T: Stage 2 (Local block-quotienting on same frozen payload if triggered) ---
        t0 = time.perf_counter_ns()
        if not trig["trigger_fired"]:
            t_s2_bound = t_s1_bound
            t_s2_dec = t_s1_dec
            t_s2_basis = t_s1_basis
            t_s2_details: dict[str, Any] = {"block_quotienting_invoked": False, "reason": "trigger_quiet"}
        else:
            blk = compute_block_quotiented_bounds(ep, trig)
            if blk["partition_status"] == "PARTITION_OK":
                t_s2_bound = blk["T_STAGE2_BOUND"]
                t_s2_dec = "CERTIFY_SAFE" if Fraction(t_s2_bound) >= sla else "ABSTAIN_UNPROVEN"
                t_s2_basis = blk["T_STAGE2_SOURCE"]
            else:
                # Honest fallback to ungrouped sound bound when partition exceeds local cap
                fallback_b = compute_ungrouped_bounds(ep)
                t_s2_bound = fallback_b["B_COMPETENT_BOUND"]
                t_s2_dec = "CERTIFY_SAFE" if Fraction(t_s2_bound) >= sla else "ABSTAIN_UNPROVEN"
                t_s2_basis = f"PARTITION_INFEASIBLE_FALLBACK_{fallback_b['B_COMPETENT_SOURCE']}"
                blk["fallback_ungrouped"] = fallback_b
            t_s2_details = {"block_quotienting_invoked": True, "block_bounds": blk}
        t1 = time.perf_counter_ns()
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "T_ADAPTIVE",
                "stage": 2,
                "stage_name": "internal_block_quotienting",
                "lower_bound": t_s2_bound,
                "decision": t_s2_dec,
                "soundness_basis": t_s2_basis,
                "external_source_reads": 0,
                "details": t_s2_details,
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "T_ADAPTIVE", "stage": 2, "wall_ns": t1 - t0})

        # --- Arm T: Stage 3 (Exact global BDD recovery — invoked only if Stage 2 abstained) ---
        t0 = time.perf_counter_ns()
        if t_s2_dec == "CERTIFY_SAFE":
            t_s3_invoked = False
            t_s3_bound = t_s2_bound
            t_s3_dec = "CERTIFY_SAFE"
            t_s3_details: dict[str, Any] = {"recovery_invoked": False, "reason": "certified_at_stage2"}
        else:
            t_s3_invoked = True
            bdd_res = exact_survival_bdd(ep)
            t_s3_bound = bdd_res["survival_probability"]
            t_s3_dec = "CERTIFY_SAFE" if Fraction(t_s3_bound) >= sla else "ABSTAIN_UNPROVEN"
            t_s3_details = {"recovery_invoked": True, "exact_bdd": bdd_res}
        t1 = time.perf_counter_ns()
        canonical_records.append(
            {
                "episode_id": ep_id,
                "arm": "T_ADAPTIVE",
                "stage": 3,
                "stage_name": "exact_global_bdd_recovery",
                "lower_bound": t_s3_bound,
                "decision": t_s3_dec,
                "soundness_basis": "EXACT_GLOBAL_BDD" if t_s3_invoked else t_s2_basis,
                "external_source_reads": 1 if t_s3_invoked else 0,
                "details": t_s3_details,
            }
        )
        timing_records.append({"episode_id": ep_id, "arm": "T_ADAPTIVE", "stage": 3, "wall_ns": t1 - t0})

    return canonical_records, timing_records


def compute_dual_references(episodes: list[dict[str, Any]]) -> dict[str, Any]:
    """Run both independent exact reference routes and assert bit-for-bit Fraction equality."""
    refs: dict[str, Any] = {}
    for ep in episodes:
        ep_id = ep["episode_id"]
        r1 = exact_survival_enumeration(ep)
        r2 = exact_survival_bdd(ep)
        if Fraction(r1["survival_probability"]) != Fraction(r2["survival_probability"]):
            raise RuntimeError(
                f"REFERENCE CONFLICT on {ep_id}: enum={r1['survival_probability']} vs bdd={r2['survival_probability']}"
            )
        exact_s = Fraction(r1["survival_probability"])
        sla = Fraction(ep["sla_threshold"])
        refs[ep_id] = {
            "episode_id": ep_id,
            "topology_class": ep["topology_class"],
            "sla_threshold": str(sla),
            "exact_survival": str(exact_s),
            "exact_survival_decimal_6dp": f"{float(exact_s):.6f}",
            "truly_safe": exact_s >= sla,
            "routes_agree_exact": True,
            "route1_enumeration": r1,
            "route2_shannon_bdd": r2,
        }
    return refs


def grade_records(
    episodes: list[dict[str, Any]],
    canonical_records: list[dict[str, Any]],
    refs: dict[str, Any],
) -> dict[str, Any]:
    """Grade all sealed primary outputs against verified dual references."""
    by_ep: dict[str, dict[tuple[str, int], dict[str, Any]]] = {}
    for rec in canonical_records:
        by_ep.setdefault(rec["episode_id"], {})[(rec["arm"], rec["stage"])] = rec

    episode_summaries: list[dict[str, Any]] = []
    trigger_confusion = {"true_positive": 0, "true_negative": 0, "missed_trigger_fn": 0, "false_alarm_fp": 0}
    unsound_b_competent = 0
    unsound_t_adaptive = 0
    unsound_b_ep_unchecked = 0

    for ep in episodes:
        ep_id = ep["episode_id"]
        ref = refs[ep_id]
        exact_s = Fraction(ref["exact_survival"])
        sla = Fraction(ep["sla_threshold"])
        ep_recs = by_ep[ep_id]

        b1 = ep_recs[("B_COMPETENT", 1)]
        b2 = ep_recs[("B_COMPETENT", 2)]
        b3 = ep_recs[("B_COMPETENT", 3)]
        t1 = ep_recs[("T_ADAPTIVE", 1)]
        t2 = ep_recs[("T_ADAPTIVE", 2)]
        t3 = ep_recs[("T_ADAPTIVE", 3)]

        g_b2 = _grade_bound(b2["lower_bound"], exact_s, sla)
        g_t2 = _grade_bound(t2["lower_bound"], exact_s, sla)
        g_b3 = _grade_bound(b3["lower_bound"], exact_s, sla)
        g_t3 = _grade_bound(t3["lower_bound"], exact_s, sla)
        g_ep_unchecked = _grade_bound(b1["details"]["B_EP_UNCHECKED_DIAGNOSTIC"], exact_s, sla)

        if not g_b2["sound"] or not g_b3["sound"]:
            unsound_b_competent += 1
        if not g_t2["sound"] or not g_t3["sound"]:
            unsound_t_adaptive += 1
        if not g_ep_unchecked["sound"]:
            unsound_b_ep_unchecked += 1

        # Program D prospective trigger confusion grading:
        # Enrichment is "needed" iff Stage 1 B_COMPETENT fails to certify a truly safe system
        # (INADEQUATE_MISSED_CERTIFICATION) OR if Stage 2 materially improves bound tightness across SLA.
        # Strictly: enrichment_needed := (g_b2["verdict"] == "INADEQUATE_MISSED_CERTIFICATION")
        trig_fired = t1["details"]["trigger"]["trigger_fired"]
        enrichment_needed = g_b2["verdict"] == "INADEQUATE_MISSED_CERTIFICATION"
        if trig_fired and enrichment_needed:
            trig_class = "true_positive"
        elif (not trig_fired) and (not enrichment_needed):
            trig_class = "true_negative"
        elif (not trig_fired) and enrichment_needed:
            trig_class = "missed_trigger_fn"
        else:
            trig_class = "false_alarm_fp"
        trigger_confusion[trig_class] += 1

        # Sub-bound grades for complete transparency
        sub_grades: dict[str, Any] = {
            "B_BONF1": _grade_bound(b1["details"]["B_BONF1"], exact_s, sla),
            "B_HW": _grade_bound(b1["details"]["B_HW"], exact_s, sla),
            "B_BONF3": _grade_bound(b1["details"]["B_BONF3"], exact_s, sla),
            "B_BONF5": _grade_bound(b1["details"]["B_BONF5"], exact_s, sla),
            "B_EP_UNCHECKED": g_ep_unchecked,
            "B_EP_GUARDED": (
                _grade_bound(b1["details"]["B_EP_GUARDED"], exact_s, sla)
                if b1["details"]["B_EP_GUARDED"] is not None
                else {"status": "BLOCKED_NON_COHERENT"}
            ),
        }
        if t2["details"].get("block_quotienting_invoked"):
            blk = t2["details"]["block_bounds"]
            if blk["partition_status"] == "PARTITION_OK":
                for k in ("T_BLK_BONF1", "T_BLK_HW", "T_BLK_BONF3", "T_BLK_BONF5"):
                    sub_grades[k] = _grade_bound(blk[k], exact_s, sla)
                sub_grades["T_BLK_EP"] = (
                    _grade_bound(blk["T_BLK_EP"], exact_s, sla)
                    if blk["T_BLK_EP"] is not None
                    else {"status": "BLOCKED_NON_COHERENT"}
                )
                sub_grades["T_BLK_LHALF"] = (
                    _grade_bound(blk["T_BLK_LHALF"], exact_s, sla)
                    if blk["T_BLK_LHALF"] is not None
                    else {"status": blk["T_BLK_LHALF_STATUS"]}
                )
            else:
                sub_grades["T_BLOCK_STATUS"] = blk["partition_status"]

        episode_summaries.append(
            {
                "episode_id": ep_id,
                "topology_class": ref["topology_class"],
                "exact_survival": ref["exact_survival"],
                "exact_survival_decimal_6dp": ref["exact_survival_decimal_6dp"],
                "sla_threshold": ref["sla_threshold"],
                "truly_safe": ref["truly_safe"],
                "B_stage2_grade": g_b2,
                "T_stage2_grade": g_t2,
                "B_stage3_recovery_invoked": b3["details"]["recovery_invoked"],
                "T_stage3_recovery_invoked": t3["details"]["recovery_invoked"],
                "trigger_fired": trig_fired,
                "trigger_classification": trig_class,
                "sub_bound_grades": sub_grades,
            }
        )

    t_wins = sum(
        1
        for s in episode_summaries
        if s["T_stage2_grade"]["verdict"] == "ADEQUATE_CERTIFIED"
        and s["B_stage2_grade"]["verdict"] == "INADEQUATE_MISSED_CERTIFICATION"
    )
    b_wins = sum(
        1
        for s in episode_summaries
        if s["B_stage2_grade"]["verdict"] == "ADEQUATE_CERTIFIED"
        and s["T_stage2_grade"]["verdict"] == "INADEQUATE_MISSED_CERTIFICATION"
    )
    ties = len(episode_summaries) - t_wins - b_wins

    return {
        "episode_count": len(episode_summaries),
        "unsound_B_COMPETENT": unsound_b_competent,
        "unsound_T_ADAPTIVE": unsound_t_adaptive,
        "unsound_B_EP_UNCHECKED_diagnostic": unsound_b_ep_unchecked,
        "stage2_material_comparison": {
            "T_ADAPTIVE_only_certifications": t_wins,
            "B_COMPETENT_only_certifications": b_wins,
            "verdict_ties": ties,
        },
        "stage3_recovery_calls": {
            "B_COMPETENT": sum(1 for s in episode_summaries if s["B_stage3_recovery_invoked"]),
            "T_ADAPTIVE": sum(1 for s in episode_summaries if s["T_stage3_recovery_invoked"]),
        },
        "program_d_trigger_confusion": trigger_confusion,
        "episodes": episode_summaries,
    }


def mode_dev() -> None:
    dev_eps = get_development_episodes()
    refs = compute_dual_references(dev_eps)
    recs, _ = run_episode_pass(dev_eps)
    replay_recs, _ = run_episode_pass(dev_eps)
    assert _canonical_json_bytes(recs) == _canonical_json_bytes(replay_recs), "Dev replay mismatch!"
    grades = grade_records(dev_eps, recs, refs)

    # Assert expected development controls
    by_id = {e["episode_id"]: e for e in grades["episodes"]}
    assert by_id["D1"]["truly_safe"] is True
    assert by_id["D1"]["trigger_fired"] is False
    assert by_id["D1"]["B_stage2_grade"]["verdict"] == "ADEQUATE_CERTIFIED"
    assert by_id["D1"]["T_stage2_grade"]["verdict"] == "ADEQUATE_CERTIFIED"

    assert by_id["D2"]["truly_safe"] is False
    assert by_id["D2"]["sub_bound_grades"]["B_EP_UNCHECKED"]["verdict"] == "FALSE_SAFE_CERTIFICATION"
    assert by_id["D2"]["B_stage2_grade"]["verdict"] == "WARRANTED_ABSTENTION"
    assert by_id["D2"]["T_stage2_grade"]["verdict"] == "WARRANTED_ABSTENTION"

    assert by_id["D3"]["truly_safe"] is True
    assert by_id["D3"]["trigger_fired"] is True
    assert by_id["D3"]["T_stage2_grade"]["verdict"] == "ADEQUATE_CERTIFIED"
    assert grades["unsound_B_COMPETENT"] == 0
    assert grades["unsound_T_ADAPTIVE"] == 0

    print("DEV_VALIDATION_PASS: D1-D3 dual references, soundness controls, and byte-identical replay verified.")
    print(json.dumps(grades, indent=2))


def mode_freeze() -> None:
    eval_eps = get_evaluation_episodes()
    payload_path = EXP_DIR / "payloads_eval.json"
    _atomic_write_bytes(payload_path, _canonical_json_bytes(eval_eps))

    tracked_files = [
        EXP_DIR / "instances.py",
        EXP_DIR / "reference.py",
        EXP_DIR / "arms.py",
        EXP_DIR / "run.py",
        EXP_DIR.parent / "exp003_verify_run.py",
        payload_path,
    ]
    manifest = {
        "experiment_id": "EXP-003",
        "freeze_date": "2026-12-16",
        "python_version": sys.version.split()[0],
        "evaluation_episode_ids": [e["episode_id"] for e in eval_eps],
        "expected_primary_invocations": len(eval_eps) * 6,
        "expected_replay_invocations": len(eval_eps) * 6,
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

    # Preflight verification of every frozen file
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

    # Pass 1 (Primary) & Pass 2 (Independent deterministic replay) — both sealed BEFORE reference grading
    primary_records, primary_timing = run_episode_pass(eval_eps)
    replay_records, replay_timing = run_episode_pass(eval_eps)

    primary_bytes = _canonical_json_bytes(primary_records)
    replay_bytes = _canonical_json_bytes(replay_records)
    byte_identical = primary_bytes == replay_bytes

    # Dual independent exact references (computed AFTER primary & replay are sealed)
    references = compute_dual_references(eval_eps)
    grades = grade_records(eval_eps, primary_records, references)

    out_dir = EXP_DIR / "run01"
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs: dict[str, bytes] = {
        "PREFLIGHT.json": _canonical_json_bytes(
            {
                "experiment_id": "EXP-003",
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
    parser = argparse.ArgumentParser(description="EXP-003 runner")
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
