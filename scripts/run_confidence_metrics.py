import argparse
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from sklearn.metrics import roc_auc_score


def compute_auroc(scores: List[float], labels: List[int]) -> Optional[float]:
    """Compute AUROC using scikit-learn."""
    if not scores:
        return None

    # roc_auc_score requires both classes to be present.
    if len(set(labels)) < 2:
        return None

    return float(roc_auc_score(labels, scores))


def compute_metrics(confidence: List[float], correctness: List[int]) -> Dict[str, Optional[float]]:
    if not confidence:
        return {
            "accuracy": None,
            "confidence": None,
            "auroc": None,
            "count": 0,
        }

    accuracy = sum(correctness) / len(correctness)
    mean_conf = sum(confidence) / len(confidence)
    auroc = compute_auroc(confidence, correctness)

    return {
        "accuracy": float(accuracy),
        "confidence": float(mean_conf),
        "auroc": auroc,
        "count": len(confidence),
    }


def load_json(path: Path) -> Dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def collect_task_data(
    pred_path: Path,
    human_path: Path,
) -> Tuple[List[float], List[int]]:
    pred = load_json(pred_path)
    human = load_json(human_path)

    human_by_req = {
        req.get("requirement_id"): req.get("satisfied")
        for req in human.get("requirements", [])
    }

    confidence: List[float] = []
    correctness: List[int] = []

    for row in pred.get("judge_stats", []):
        req_id = row.get("requirement_index")
        pred_sat = row.get("satisfied")
        llm_stats = row.get("llm_stats", {})
        conf = llm_stats.get("confidence")

        human_sat = human_by_req.get(req_id)

        if conf is None or pred_sat is None or human_sat is None:
            continue

        conf = float(max(0.0, min(1.0, conf)))
        is_correct = int(bool(pred_sat) == bool(human_sat))

        confidence.append(conf)
        correctness.append(is_correct)

    return confidence, correctness


def parse_task_num(task_name: str) -> int:
    head = task_name.split("_", 1)[0]
    return int(head)


def is_task_file(path: Path) -> bool:
    try:
        parse_task_num(path.stem)
        return True
    except ValueError:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute simple confidence calibration metrics.")
    parser.add_argument("--benchmark_dir", type=str, required=True, help="Path to benchmark folder")
    parser.add_argument("--developer_agent", type=str, required=True, help="OpenHands / MetaGPT / GPT-Pilot")
    parser.add_argument("--setting", type=str, default="black_box", help="Judgment setting (default: black_box)")
    parser.add_argument("--task_number", type=int, help="Optional task number filter (e.g., 39)")
    parser.add_argument("--save_json", type=str, help="Optional path to save metrics JSON")
    args = parser.parse_args()

    benchmark_dir = Path(args.benchmark_dir)
    pred_dir = benchmark_dir / "judgment" / args.developer_agent / "agent_as_a_judge" / args.setting
    human_dir = benchmark_dir / "judgment" / args.developer_agent / "human_as_a_judge"

    if not pred_dir.exists():
        raise FileNotFoundError(f"Prediction directory not found: {pred_dir}")
    if not human_dir.exists():
        raise FileNotFoundError(f"Human judgment directory not found: {human_dir}")

    pred_files = [p for p in pred_dir.glob("*.json") if is_task_file(p)]
    pred_files = sorted(pred_files, key=lambda p: parse_task_num(p.stem))

    if args.task_number is not None:
        pred_files = [p for p in pred_files if parse_task_num(p.stem) == args.task_number]

    all_conf: List[float] = []
    all_correct: List[int] = []
    per_task: Dict[str, Dict[str, Optional[float]]] = {}

    for pred_file in pred_files:
        human_file = human_dir / pred_file.name
        if not human_file.exists():
            continue

        conf, correct = collect_task_data(pred_file, human_file)
        task_metrics = compute_metrics(conf, correct)

        if task_metrics["count"] == 0:
            continue

        per_task[pred_file.stem] = task_metrics
        all_conf.extend(conf)
        all_correct.extend(correct)

    overall = compute_metrics(all_conf, all_correct)

    print("\n=== Confidence Estimation Metrics ===")
    print(f"Developer Agent: {args.developer_agent}")
    print(f"Setting: {args.setting}")
    print(f"Tasks Evaluated: {len(per_task)}")
    print(f"Samples (requirements): {overall['count']}")

    if overall["count"]:
        print(f"Accuracy:   {overall['accuracy']:.4f}")
        print(f"Confidence: {overall['confidence']:.4f}")
        if overall["auroc"] is None:
            print("AUROC:      N/A (requires both correct and incorrect samples)")
        else:
            print(f"AUROC:      {overall['auroc']:.4f}")

    if per_task:
        print("\nPer-task summary:")
        for task_name, metrics in per_task.items():
            auroc_txt = "N/A" if metrics["auroc"] is None else f"{metrics['auroc']:.3f}"
            print(
                f"- {task_name}: acc={metrics['accuracy']:.3f}, conf={metrics['confidence']:.3f}, "
                f"auroc={auroc_txt}, n={metrics['count']}"
            )

    if args.save_json:
        out_path = Path(args.save_json)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "developer_agent": args.developer_agent,
            "setting": args.setting,
            "overall": overall,
            "per_task": per_task,
        }
        with out_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        print(f"\nSaved metrics JSON to: {out_path}")


if __name__ == "__main__":
    main()
