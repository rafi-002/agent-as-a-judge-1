# Confidence Metrics Script Explained

This document explains how `scripts/run_confidence_metrics.py` works in its current implementation.

## Script Purpose

The script compares:
- Agent-as-a-Judge outputs (predictions + confidence), and
- Human judgments (ground truth labels)

Then it computes three metrics:
- Accuracy
- Mean Confidence
- AUROC

Primary file: `scripts/run_confidence_metrics.py`

## 1. AUROC Calculation (scikit-learn)

The script imports:

```python
from sklearn.metrics import roc_auc_score
```

and computes AUROC via:

```python
def compute_auroc(scores: List[float], labels: List[int]) -> Optional[float]:
    if not scores:
        return None

    # roc_auc_score requires both classes to be present.
    if len(set(labels)) < 2:
        return None

    return float(roc_auc_score(labels, scores))
```

What this does:
- Treats `labels` as correctness labels (`1 = correct`, `0 = incorrect`).
- Uses `roc_auc_score(labels, scores)` directly.
- Returns `None` when AUROC is undefined (no samples or only one class).

## 2. Metric Aggregation

```python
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
```

What this does:
- `accuracy`: fraction of correct judgments.
- `confidence`: average reported confidence.
- `auroc`: discrimination of correct vs incorrect by confidence.

## 3. Reading JSON Inputs

```python
def load_json(path: Path) -> Dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)
```

What this does:
- Loads both agent output files and human judgment files as Python dicts.

## 4. Matching Requirements and Building Samples

```python
def collect_task_data(pred_path: Path, human_path: Path) -> Tuple[List[float], List[int]]:
    pred = load_json(pred_path)
    human = load_json(human_path)

    human_by_req = {
        req.get("requirement_id"): req.get("satisfied")
        for req in human.get("requirements", [])
    }
```

What this does:
- Builds a lookup table from human labels by `requirement_id`.

```python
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
```

What this does:
- Iterates over `judge_stats` from AaaJ output.
- Matches each row with human label using requirement id.
- Skips incomplete rows.
- Clamps confidence to `[0, 1]`.
- Creates correctness label:
  - `1` if AaaJ `satisfied` equals human `satisfied`
  - `0` otherwise.

## 5. Locating Prediction and Human Folders

```python
parser = argparse.ArgumentParser(...)
parser.add_argument("--benchmark_dir", ...)
parser.add_argument("--developer_agent", ...)
parser.add_argument("--setting", default="black_box", ...)
parser.add_argument("--task_number", type=int, ...)
parser.add_argument("--save_json", type=str, ...)
```

What this does:
- Defines command-line options for selecting agent, setting, optional task filter, and optional output JSON.

```python
benchmark_dir = Path(args.benchmark_dir)
pred_dir = benchmark_dir / "judgment" / args.developer_agent / "agent_as_a_judge" / args.setting
human_dir = benchmark_dir / "judgment" / args.developer_agent / "human_as_a_judge"
```

What this does:
- `pred_dir`: model judgments and confidence.
- `human_dir`: human labels used as ground truth.

## 6. Task File Filtering, Per-task, and Overall Aggregation

```python
pred_files = [p for p in pred_dir.glob("*.json") if is_task_file(p)]
pred_files = sorted(pred_files, key=lambda p: parse_task_num(p.stem))
if args.task_number is not None:
    pred_files = [p for p in pred_files if parse_task_num(p.stem) == args.task_number]
```

What this does:
- Filters out non-task files (for example `confidence_metrics.json`) before sorting.
- Loads only valid task files and optionally narrows to one task.

Helper used above:

```python
def is_task_file(path: Path) -> bool:
    try:
        parse_task_num(path.stem)
        return True
    except ValueError:
        return False
```

Per-task aggregation:

```python
for pred_file in pred_files:
    human_file = human_dir / pred_file.name
    if not human_file.exists():
        continue

    conf, correct = collect_task_data(pred_file, human_file)
    task_metrics = compute_metrics(conf, correct)
```

What this does:
- Processes only tasks that exist in both prediction and human folders.
- Computes metrics per task and then extends overall arrays.

## 7. Reporting and Optional JSON Export

```python
print("\n=== Confidence Estimation Metrics ===")
print(f"Developer Agent: {args.developer_agent}")
print(f"Setting: {args.setting}")
print(f"Tasks Evaluated: {len(per_task)}")
print(f"Samples (requirements): {overall['count']}")
```

What this does:
- Prints top-level summary and overall metrics.

```python
if args.save_json:
    payload = {
        "developer_agent": args.developer_agent,
        "setting": args.setting,
        "overall": overall,
        "per_task": per_task,
    }
    json.dump(payload, f, indent=2)
```

What this does:
- Saves reproducible metrics output for later analysis.

## Data Flow Summary

1. Read AaaJ output from `benchmark/judgment/<agent>/agent_as_a_judge/<setting>/*.json`.
2. Read human labels from `benchmark/judgment/<agent>/human_as_a_judge/*.json`.
3. Match requirements by id.
4. Build `(confidence, correctness)` pairs.
5. Compute Accuracy, Confidence, and sklearn AUROC per task and overall.
6. Optionally save metrics JSON via `--save_json`.

## Example Command

```bash
python scripts/run_confidence_metrics.py \
  --benchmark_dir benchmark \
  --developer_agent MetaGPT \
  --setting black_box \
  --save_json benchmark/judgment/MetaGPT/agent_as_a_judge/black_box/confidence_metrics.json
```
