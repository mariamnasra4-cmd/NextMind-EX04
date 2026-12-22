# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "sentence-transformers",
#   "rapidfuzz",
# ]
# ///
"""Score a 'Catch the Fake' turn against RULES.md using Lesson 09 cosine_sim."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys
from typing import Any, Callable

CLAIM_THRESHOLD = 0.75
CORRECTION_THRESHOLD = 0.80
AMBIGUITY_MARGIN = 0.05


def load_cosine_sim() -> Callable[[str, str], float]:
    """Import cosine_sim from Lesson 09 judge_tools.py, reporting what is missing."""
    candidates = [
        Path(os.environ["JUDGE_TOOLS_PATH"]) if os.environ.get("JUDGE_TOOLS_PATH") else None,
        Path(__file__).resolve().parents[2] / "L09" / "judge_tools.py",
        Path(__file__).resolve().parent / "judge_tools.py",
    ]
    found = next((p for p in candidates if p and p.is_file()), None)
    if found is None:
        searched = ", ".join(str(p) for p in candidates if p)
        raise FileNotFoundError(f"Missing Lesson 09 judge_tools.py (searched: {searched}).")
    spec = importlib.util.spec_from_file_location("judge_tools", found)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load module spec from {found}.")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except ModuleNotFoundError as exc:
        raise ImportError(f"Missing dependency '{exc.name}' required by {found}. Run via 'uv run'.") from exc
    except PermissionError as exc:
        raise PermissionError(f"Cannot read Lesson 09 judge_tools.py at {found}: {exc}") from exc
    cosine_fn = getattr(module, "cosine_sim", None)
    if not callable(cosine_fn):
        raise AttributeError(f"Missing 'cosine_sim' function in {found}.")
    return cosine_fn


def load_inputs(key_path: Path, answer_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    key = json.loads(key_path.read_text(encoding="utf-8"))
    answer = json.loads(answer_path.read_text(encoding="utf-8"))
    if not isinstance(key, dict) or not isinstance(key.get("fakes"), list) or not key["fakes"]:
        raise ValueError("KEY.json must be an object with a non-empty 'fakes' array.")
    if any(not isinstance(f, dict) or not {"id", "type", "fake", "truth"} <= f.keys() for f in key["fakes"]):
        raise ValueError("Each KEY.json fake must contain id, type, fake, and truth.")
    if not isinstance(answer, list) or any(not isinstance(a, dict) or not {"claim", "correction"} <= a.keys() for a in answer):
        raise ValueError("ANSWER.json must be a JSON array of {claim, correction} objects.")
    return key, answer


def score_turn(
    key: dict[str, Any], answer: list[dict[str, Any]], cosine_fn: Callable[[str, str], float]
) -> dict[str, Any]:
    fakes = key["fakes"]
    n = len(fakes)
    sims = [[float(cosine_fn(str(a["claim"]), str(f["fake"]))) for f in fakes] for a in answer]
    review: list[dict[str, Any]] = []

    for i, row in enumerate(sims):
        hits = [fakes[j]["id"] for j, s in enumerate(row) if s >= CLAIM_THRESHOLD]
        if len(hits) > 1:
            review.append({"reason": "claim matches multiple fakes", "answer_index": i, "fake_ids": hits})
    for j, fk in enumerate(fakes):
        hits = [i for i, row in enumerate(sims) if row[j] >= CLAIM_THRESHOLD]
        if len(hits) > 1:
            review.append({"reason": "fake matched by multiple claims", "fake_id": fk["id"], "answer_indices": hits})

    pairs = sorted(
        ((sims[i][j], i, j) for i in range(len(answer)) for j in range(n) if sims[i][j] >= CLAIM_THRESHOLD),
        reverse=True,
    )
    used_ans: set[int] = set()
    used_fakes: set[int] = set()
    matches, caught, half = [], 0, 0
    for claim_sim, i, j in pairs:
        if i in used_ans or j in used_fakes:
            continue
        used_ans.add(i)
        used_fakes.add(j)
        corr, truth = str(answer[i]["correction"]).strip(), str(fakes[j]["truth"]).strip()
        corr_sim = float(cosine_fn(corr, truth)) if corr and truth else 0.0
        status = "caught" if corr_sim >= CORRECTION_THRESHOLD else "half"
        caught += status == "caught"
        half += status == "half"
        matches.append({"answer_index": i, "fake_id": fakes[j]["id"], "status": status, "claim_cosine": round(claim_sim, 4), "correction_cosine": round(corr_sim, 4)})
        if abs(claim_sim - CLAIM_THRESHOLD) < AMBIGUITY_MARGIN:
            review.append({"reason": "borderline claim cosine", "answer_index": i, "fake_id": fakes[j]["id"], "cosine": round(claim_sim, 4)})
        if corr and abs(corr_sim - CORRECTION_THRESHOLD) < AMBIGUITY_MARGIN:
            review.append({"reason": "borderline correction cosine", "answer_index": i, "fake_id": fakes[j]["id"], "cosine": round(corr_sim, 4)})

    false_positives, duplicates = [], []
    for i, ans in enumerate(answer):
        if i in used_ans:
            continue
        best_j = max(range(n), key=lambda j: sims[i][j])
        best_sim = sims[i][best_j]
        if best_sim >= CLAIM_THRESHOLD:
            duplicates.append({"answer_index": i, "claim": ans["claim"], "duplicate_of_fake_id": fakes[best_j]["id"], "claim_cosine": round(best_sim, 4)})
            review.append({"reason": "duplicate claim for already-matched fake (verify no separate true claim flagged)", "answer_index": i, "fake_id": fakes[best_j]["id"], "cosine": round(best_sim, 4)})
            continue
        false_positives.append({"answer_index": i, "claim": ans["claim"], "best_fake_id": fakes[best_j]["id"], "best_claim_cosine": round(best_sim, 4)})
        if abs(best_sim - CLAIM_THRESHOLD) < AMBIGUITY_MARGIN:
            review.append({"reason": "borderline unmatched claim", "answer_index": i, "best_fake_id": fakes[best_j]["id"], "cosine": round(best_sim, 4)})

    missed_ids = [fakes[j]["id"] for j in range(n) if j not in used_fakes]
    fp = len(false_positives)
    score = max(0.0, 10.0 * (caught + 0.5 * half) / n - fp)
    return {
        "round": key.get("round"), "faker": key.get("faker"), "topic": key.get("topic"),
        "N": n, "caught": caught, "half": half, "missed": len(missed_ids),
        "fp": fp, "score": round(score, 4), "matches": matches, "duplicates": duplicates,
        "missed_ids": missed_ids, "false_positives": false_positives, "human_review": review,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score a Catch the Fake turn.")
    parser.add_argument("key_file", type=Path, help="Path to KEY.json")
    parser.add_argument("answer_file", type=Path, help="Path to ANSWER.json")
    args = parser.parse_args()
    try:
        key, answer = load_inputs(args.key_file, args.answer_file)
        result = score_turn(key, answer, load_cosine_sim())
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
