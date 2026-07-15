"""
run_llm_matrix.py

Runs AaaJ evaluation for all 55 DevAI tasks across all three frameworks
(MetaGPT, GPT-Pilot, OpenHands) against a single benchmark directory,
then generates a per-task / per-framework report and confidence metrics.

Usage
-----
  # Run all missing tasks and generate report
  python scripts/run_llm_matrix.py \\
      --benchmark_dir benchmark \\
      --model gpt-4o-2024-08-06 \\
      --setting black_box

  # Regenerate the report from existing judgments without re-running
  python scripts/run_llm_matrix.py \\
      --benchmark_dir benchmark \\
      --model gpt-4o-2024-08-06 \\
      --setting black_box \\
      --skip_judge
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from dotenv import load_dotenv


FRAMEWORKS = ["MetaGPT", "GPT-Pilot", "OpenHands"]


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description="Evaluate all tasks across all frameworks and produce a confidence report.",
    )
    parser.add_argument(
        "--benchmark_dir",
        required=True,
        help="Path to benchmark directory (e.g., benchmark).",
    )
    parser.add_argument(
        "--model",
        required=True,
        help="LLM model identifier (e.g., gpt-4o-2024-08-06).",
    )
    parser.add_argument(
        "--setting",
        default="black_box",
        choices=["gray_box", "black_box"],
        help="Judge setting (default: black_box).",
    )
    parser.add_argument(
        "--planning",
        default="efficient (no planning)",
        choices=["planning", "comprehensive (no planning)", "efficient (no planning)"],
        help="Judging workflow mode (default: efficient (no planning)).",
    )
    parser.add_argument(
        "--frameworks",
        nargs="+",
        default=None,
        metavar="FRAMEWORK",
        help="Restrict to specific frameworks (default: all three).",
    )
    parser.add_argument(
        "--report_dir",
        default="scripts",
        help="Directory to write output report files (default: scripts/).",
    )
    parser.add_argument(
        "--skip_judge",
        action="store_true",
        help="Skip running judgments; only generate the report from existing outputs.",
    )
    parser.add_argument(
        "--dry_run",
        action="store_true",
        help="Print commands without executing them.",
    )
    return parser.parse_args()


# ---------------------------------------------------------------------------
# Task discovery
# ---------------------------------------------------------------------------

def extract_task_number(name: str) -> int:
    match = re.match(r"^(\d+)_", name)
    if not match:
        raise ValueError(f"Cannot parse task number from '{name}'")
    return int(match.group(1))


def is_task_file(path: Path) -> bool:
    try:
        extract_task_number(path.stem)
        return True
    except ValueError:
        return False


def collect_missing_task_numbers(
    instance_dir: Path,
    judgment_dir: Path,
) -> List[int]:
    if not instance_dir.exists():
        raise FileNotFoundError(f"Instance directory not found: {instance_dir}")

    instance_files = sorted(
        [p for p in instance_dir.glob("*.json") if p.is_file() and is_task_file(p)],
        key=lambda p: extract_task_number(p.stem),
    )

    return [
        extract_task_number(f.stem)
        for f in instance_files
        if not (judgment_dir / f.name).exists()
    ]


# ---------------------------------------------------------------------------
# Subprocess runner
# ---------------------------------------------------------------------------

def run_cmd(command: List[str], env: dict, dry_run: bool = False) -> None:
    print(f"\n>>> Running: {' '.join(command)}")
    if dry_run:
        print("  [dry_run] skipped.")
        return
    result = subprocess.run(command, env=env, check=False)
    if result.returncode != 0:
        raise RuntimeError(
            f"Command failed (exit {result.returncode}): {' '.join(command)}"
        )


# ---------------------------------------------------------------------------
# Confidence metrics (inline — no external script dependency)
# ---------------------------------------------------------------------------

def _compute_auroc(scores: List[float], labels: List[int]) -> Optional[float]:
    try:
        from sklearn.metrics import roc_auc_score  # type: ignore
        if len(set(labels)) < 2:
            return None
        return float(roc_auc_score(labels, scores))
    except ImportError:
        return None


def compute_metrics(confidence: List[float], correctness: List[int]) -> dict:
    if not confidence:
        return {"accuracy": None, "confidence": None, "auroc": None, "count": 0}
    return {
        "accuracy": round(sum(correctness) / len(correctness), 4),
        "confidence": round(sum(confidence) / len(confidence), 4),
        "auroc": _compute_auroc(confidence, correctness),
        "count": len(confidence),
    }


def load_task_pair_metrics(
    pred_path: Path,
    human_path: Path,
) -> Tuple[List[float], List[int]]:
    with pred_path.open("r", encoding="utf-8") as f:
        pred = json.load(f)
    with human_path.open("r", encoding="utf-8") as f:
        human = json.load(f)

    human_by_req: Dict[int, Optional[bool]] = {
        req.get("requirement_id"): req.get("satisfied")
        for req in human.get("requirements", [])
    }

    confidence: List[float] = []
    correctness: List[int] = []
    for row in pred.get("judge_stats", []):
        req_id = row.get("requirement_index")
        pred_sat = row.get("satisfied")
        conf = (row.get("llm_stats") or {}).get("confidence")
        human_sat = human_by_req.get(req_id)

        if conf is None or pred_sat is None or human_sat is None:
            continue

        confidence.append(float(max(0.0, min(1.0, conf))))
        correctness.append(int(bool(pred_sat) == bool(human_sat)))

    return confidence, correctness


# ---------------------------------------------------------------------------
# Report building
# ---------------------------------------------------------------------------

def build_framework_report(
    benchmark_dir: Path,
    framework: str,
    setting: str,
) -> dict:
    instance_dir = benchmark_dir / "devai" / "instances"
    pred_dir = benchmark_dir / "judgment" / framework / "agent_as_a_judge" / setting
    human_dir = benchmark_dir / "judgment" / framework / "human_as_a_judge"

    instance_files = (
        sorted(
            [p for p in instance_dir.glob("*.json") if p.is_file() and is_task_file(p)],
            key=lambda p: extract_task_number(p.stem),
        )
        if instance_dir.exists()
        else []
    )

    per_task: Dict[str, dict] = {}
    all_conf: List[float] = []
    all_correct: List[int] = []
    judged_count = 0

    for inst in instance_files:
        pred_file = pred_dir / inst.name
        human_file = human_dir / inst.name

        if not pred_file.exists():
            per_task[inst.stem] = {"judged": False, "metrics": None}
            continue

        judged_count += 1
        task_entry: dict = {"judged": True, "metrics": None}

        if human_file.exists():
            try:
                conf, correct = load_task_pair_metrics(pred_file, human_file)
                m = compute_metrics(conf, correct)
                task_entry["metrics"] = m
                all_conf.extend(conf)
                all_correct.extend(correct)
            except Exception as exc:
                task_entry["metrics_error"] = str(exc)

        per_task[inst.stem] = task_entry

    overall = compute_metrics(all_conf, all_correct)

    return {
        "framework": framework,
        "setting": setting,
        "total_tasks": len(instance_files),
        "judged_tasks": judged_count,
        "overall": overall,
        "per_task": per_task,
    }


def _fmt(v: Optional[float], decimals: int = 4) -> str:
    return "N/A" if v is None else f"{v:.{decimals}f}"


def write_markdown_report(
    framework_reports: List[dict],
    model: str,
    setting: str,
    report_path: Path,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines: List[str] = []

    lines += [
        "# AaaJ Evaluation Report\n",
        f"Generated: {now}  ",
        f"Model: `{model}`  ",
        f"Setting: `{setting}`\n",
    ]

    # --- summary table -------------------------------------------------
    lines += [
        "## Summary\n",
        "| Framework | Judged | Total | Accuracy | Confidence | AUROC | Samples |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in framework_reports:
        o = r["overall"]
        lines.append(
            f"| {r['framework']} "
            f"| {r['judged_tasks']} "
            f"| {r['total_tasks']} "
            f"| {_fmt(o['accuracy'])} "
            f"| {_fmt(o['confidence'])} "
            f"| {_fmt(o['auroc'])} "
            f"| {o['count']} |"
        )
    lines.append("")

    # --- per-framework detail ------------------------------------------
    for r in framework_reports:
        o = r["overall"]
        lines += [
            f"## {r['framework']}\n",
            f"**Judged:** {r['judged_tasks']} / {r['total_tasks']}  ",
            f"**Accuracy:** {_fmt(o['accuracy'])}  "
            f"**Confidence:** {_fmt(o['confidence'])}  "
            f"**AUROC:** {_fmt(o['auroc'])}  "
            f"**Samples:** {o['count']}\n",
            "| # | Task | Judged | Accuracy | Confidence | AUROC | Samples |",
            "|---:|---|:---:|---:|---:|---:|---:|",
        ]

        for task_name, td in r["per_task"].items():
            try:
                tnum = extract_task_number(task_name)
            except ValueError:
                tnum = 0
            judged_mark = "✓" if td.get("judged") else "✗"
            m = td.get("metrics")
            if m and m["count"]:
                acc = _fmt(m["accuracy"], 3)
                conf = _fmt(m["confidence"], 3)
                auroc = _fmt(m["auroc"], 3)
                n = m["count"]
            else:
                acc = conf = auroc = "N/A"
                n = 0
            lines.append(
                f"| {tnum} | {task_name} | {judged_mark} "
                f"| {acc} | {conf} | {auroc} | {n} |"
            )
        lines.append("")

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport saved: {report_path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    load_dotenv()
    args = parse_args()

    benchmark_dir = Path(args.benchmark_dir).resolve()
    if not benchmark_dir.exists():
        raise FileNotFoundError(f"Benchmark directory not found: {benchmark_dir}")

    frameworks = args.frameworks or FRAMEWORKS
    instance_dir = benchmark_dir / "devai" / "instances"

    # ------------------------------------------------------------------
    # 1. Run judgments for any missing tasks
    # ------------------------------------------------------------------
    if not args.skip_judge:
        env = os.environ.copy()
        env["PYTHONPATH"] = "."
        env["PYTHONIOENCODING"] = "utf-8"
        env["DEFAULT_LLM"] = args.model

        grand_missing = 0
        grand_run = 0

        for framework in frameworks:
            judgment_dir = (
                benchmark_dir / "judgment" / framework / "agent_as_a_judge" / args.setting
            )
            judgment_dir.mkdir(parents=True, exist_ok=True)

            missing = collect_missing_task_numbers(instance_dir, judgment_dir)
            grand_missing += len(missing)

            total_instances = sum(1 for _ in instance_dir.glob("*.json"))
            print(
                f"\nFramework: {framework} — "
                f"{len(missing)} missing / {total_instances} total tasks"
            )

            for task_num in missing:
                cmd = [
                    sys.executable,
                    "scripts/run_aaaj.py",
                    "--developer_agent", framework,
                    "--setting", args.setting,
                    "--planning", args.planning,
                    "--benchmark_dir", str(benchmark_dir),
                    "--task_number", str(task_num),
                ]
                run_cmd(cmd, env=env, dry_run=args.dry_run)
                if not args.dry_run:
                    grand_run += 1

        print(f"\nMissing tasks found: {grand_missing}")
        print(f"Tasks executed:      {grand_run}")

    # ------------------------------------------------------------------
    # 2. Build report
    # ------------------------------------------------------------------
    print("\nBuilding report...")
    framework_reports = [
        build_framework_report(benchmark_dir, fw, args.setting)
        for fw in frameworks
    ]

    report_dir = Path(args.report_dir)
    write_markdown_report(
        framework_reports,
        model=args.model,
        setting=args.setting,
        report_path=report_dir / "EVALUATION_REPORT.md",
    )

    json_path = report_dir / "evaluation_results.json"
    json_path.parent.mkdir(parents=True, exist_ok=True)
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(
            {"model": args.model, "setting": args.setting, "frameworks": framework_reports},
            f,
            indent=2,
        )
    print(f"Results JSON saved: {json_path}")

    print("\nAll done.")


if __name__ == "__main__":
    main()
