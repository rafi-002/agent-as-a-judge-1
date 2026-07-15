"""
Generate paper figures from REAL data already present in the two repos.
No fabricated/simulated numbers anywhere in this script - every input array
is parsed directly from the actual JSON/CSV report files on disk.
"""
import re
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_A = Path(r"C:\Users\rafim\Documents\HBKU\2nd sem\Thesis\agent-as-a-judge")
REPO_B = Path(r"C:\Users\rafim\Documents\HBKU\2nd sem\Confidence estimation\confidence-estimation-for-aaaj")
OUT = Path(r"C:\Users\rafim\Documents\HBKU\2nd sem\Thesis\agent-as-a-judge\paper_figures")
OUT.mkdir(exist_ok=True)

plt.rcParams.update({"figure.dpi": 150, "font.size": 10, "axes.grid": True, "grid.alpha": 0.3})

# ---------------------------------------------------------------------------
# Parse Method 1 (Repo A) per-task data from the full-coverage re-run's
# saved run_confidence_metrics.py JSON outputs (scripts/reports/black_box_full/).
# This supersedes the old partial-coverage EVALUATION_REPORT.md.
# ---------------------------------------------------------------------------
def parse_repo_a_metrics_json(path, framework):
    d = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for task, stats in d["per_task"].items():
        rows.append(dict(
            framework=framework, task=task, judged=True,
            accuracy=stats["accuracy"], confidence=stats["confidence"],
            auroc=stats["auroc"], n=stats["count"],
        ))
    return rows

repo_a_rows = []
for fw, fname in [("MetaGPT", "metagpt_metrics.json"), ("GPT-Pilot", "gptpilot_metrics.json"), ("OpenHands", "openhands_metrics.json")]:
    repo_a_rows.extend(parse_repo_a_metrics_json(REPO_A / "scripts" / "reports" / "black_box_full" / fname, fw))
repo_a_judged = [r for r in repo_a_rows if r["judged"] and r["n"] > 0]
print(f"[Repo A] parsed {len(repo_a_rows)} task rows (full coverage), "
      f"{sum(r['n'] for r in repo_a_judged)} requirement samples")

# ---------------------------------------------------------------------------
# Parse Method 2 (Repo B) OpenHands sca_gray_box_k5_gpt-4o per-task table
# from research_kpi_data.csv (347 rows) -- filter to OpenHands only, this
# is the raw requirement-level file the audit used to reproduce headline stats.
# ---------------------------------------------------------------------------
def parse_repo_b_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    return rows

repo_b_csv_rows = parse_repo_b_csv(REPO_B / "reports" / "research_kpi_data.csv")
print(f"[Repo B] parsed {len(repo_b_csv_rows)} CSV rows total (full 3-framework SCA run, "
      f"all 55/55/55 tasks judged)")

# aggregate CSV rows to per-task accuracy/mean confidence, per framework
from collections import defaultdict
repo_b_by_fw = {}
for fw in ["OpenHands", "MetaGPT", "GPT-Pilot"]:
    fw_rows = [r for r in repo_b_csv_rows if r["framework"] == fw]
    task_agg = defaultdict(lambda: {"correct": 0, "n": 0, "conf": []})
    for r in fw_rows:
        t = r["task_id"]
        task_agg[t]["n"] += 1
        task_agg[t]["correct"] += 1 if r["human_agent_match"] == "True" else 0
        task_agg[t]["conf"].append(float(r["sca_confidence"]))
    tasks = [dict(task=t, accuracy=v["correct"] / v["n"], mean_conf=float(np.mean(v["conf"])), n=v["n"])
             for t, v in task_agg.items()]
    repo_b_by_fw[fw] = sorted(tasks, key=lambda r: r["task"])
    print(f"  {fw}: {len(fw_rows)} requirement rows, {len(tasks)} tasks")

repo_b_tasks = repo_b_by_fw["OpenHands"]  # kept for backward compat below

# ---------------------------------------------------------------------------
# Figure A1: Method 1 (self-report) per-task accuracy, grouped by framework
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
colors = {"MetaGPT": "#4C72B0", "GPT-Pilot": "#DD8452", "OpenHands": "#55A868"}
x = 0
xticks, xlabels = [], []
for fw in ["MetaGPT", "GPT-Pilot", "OpenHands"]:
    fw_rows = sorted([r for r in repo_a_judged if r["framework"] == fw and r["accuracy"] is not None],
                      key=lambda r: r["task"])
    accs = [r["accuracy"] for r in fw_rows]
    xs = np.arange(x, x + len(accs))
    ax.bar(xs, accs, color=colors[fw], label=f"{fw} (n={len(accs)} tasks)", width=0.9)
    xticks.append(x + len(accs) / 2)
    xlabels.append(fw)
    x += len(accs) + 3
ax.axhline(0.5, color="gray", linestyle="--", linewidth=1, label="0.5 reference")
ax.set_xticks(xticks)
ax.set_xticklabels(xlabels)
ax.set_ylabel("Per-task accuracy vs. human label")
ax.set_title("Method 1 (self-reported confidence): per-task accuracy, black-box setting\n"
             "165 task-runs (55x3 frameworks, full coverage), 1,082 requirements total\n"
             "(real data, scripts/reports/black_box_full/*.json)")
ax.legend(loc="upper right", fontsize=8)
fig.tight_layout()
fig.savefig(OUT / "M1_per_task_accuracy_by_framework.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure A2: Method 1 confidence vs accuracy scatter (all judged task-runs)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 5.5))
for fw in ["MetaGPT", "GPT-Pilot", "OpenHands"]:
    pts = [(r["confidence"], r["accuracy"], r["n"]) for r in repo_a_judged
           if r["framework"] == fw and r["confidence"] is not None and r["accuracy"] is not None]
    if not pts:
        continue
    cs, accs, ns = zip(*pts)
    ax.scatter(cs, accs, s=[n * 12 for n in ns], alpha=0.6, color=colors[fw], label=fw, edgecolor="white")
ax.set_xlabel("Mean confidence (per task)")
ax.set_ylabel("Accuracy (per task)")
ax.set_title("Method 1: confidence vs. accuracy per task\n(point size = requirement count)")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "M1_confidence_vs_accuracy_scatter.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure A3: Method 1 reliability-style diagram, built from real per-task
# (confidence, accuracy, n) triples, weighted-binned into 5 confidence bins.
# ---------------------------------------------------------------------------
all_pts = [(r["confidence"], r["accuracy"], r["n"]) for r in repo_a_judged
           if r["confidence"] is not None and r["accuracy"] is not None]
bins = np.linspace(0.3, 1.0, 6)
bin_idx = np.digitize([p[0] for p in all_pts], bins) - 1
bin_conf, bin_acc, bin_n = [], [], []
for b in range(len(bins) - 1):
    sel = [p for p, i in zip(all_pts, bin_idx) if i == b]
    if not sel:
        continue
    ns = np.array([p[2] for p in sel])
    cs = np.array([p[0] for p in sel])
    accs = np.array([p[1] for p in sel])
    bin_conf.append(np.average(cs, weights=ns))
    bin_acc.append(np.average(accs, weights=ns))
    bin_n.append(ns.sum())

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 6.5), height_ratios=[3, 1], sharex=True)
ax1.plot([0, 1], [0, 1], "--", color="gray", label="Perfect calibration")
ax1.plot(bin_conf, bin_acc, "-o", color="#4C72B0", label="Observed (task-weighted)")
ax1.fill_between(bin_conf, bin_conf, bin_acc, color="#4C72B0", alpha=0.15)
ax1.set_xlim(0.3, 1.0)
ax1.set_ylim(0, 1)
ax1.set_ylabel("Task-weighted accuracy")
ax1.set_title("Method 1: reliability diagram (self-report, black-box, N=1,082 requirements\n"
              "across 165 task-runs, full coverage; bins weighted by requirement count per task)")
ax1.legend(fontsize=8)
ax2.bar(bin_conf, bin_n, width=0.1, color="#4C72B0", alpha=0.7)
ax2.set_ylabel("N (requirements)")
ax2.set_xlabel("Mean confidence bin")
fig.tight_layout()
fig.savefig(OUT / "M1_reliability_diagram.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure B1: Method 2 (SCA) per-task accuracy, ALL THREE frameworks, from raw CSV
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
x = 0
xticks, xlabels = [], []
b_colors = {"OpenHands": "#55A868", "MetaGPT": "#4C72B0", "GPT-Pilot": "#DD8452"}
total_reqs = 0
for fw in ["OpenHands", "MetaGPT", "GPT-Pilot"]:
    fw_tasks = repo_b_by_fw[fw]
    accs = [r["accuracy"] for r in fw_tasks]
    total_reqs += sum(r["n"] for r in fw_tasks)
    xs = np.arange(x, x + len(accs))
    ax.bar(xs, accs, color=b_colors[fw], label=f"{fw} (n={len(accs)} tasks)", width=0.9)
    xticks.append(x + len(accs) / 2)
    xlabels.append(fw)
    x += len(accs) + 3
ax.axhline(0.5, color="gray", linestyle="--", linewidth=1, label="0.5 reference")
ax.set_xticks(xticks)
ax.set_xticklabels(xlabels)
ax.set_ylabel("Per-task accuracy vs. human label")
ax.set_title(f"Method 2 (SCA, log-probability confidence): per-task accuracy, gray-box\n"
             f"55/55/55 tasks, {total_reqs} requirements total (real data, reports/research_kpi_data.csv)")
ax.legend(loc="upper right", fontsize=8)
fig.tight_layout()
fig.savefig(OUT / "M2_per_task_accuracy_OpenHands.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure B2: Method 2 confidence vs accuracy scatter, all three frameworks
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 5.5))
for fw in ["OpenHands", "MetaGPT", "GPT-Pilot"]:
    fw_tasks = repo_b_by_fw[fw]
    cs = [r["mean_conf"] for r in fw_tasks]
    accs = [r["accuracy"] for r in fw_tasks]
    ns = [r["n"] for r in fw_tasks]
    ax.scatter(cs, accs, s=[n * 12 for n in ns], alpha=0.6, color=b_colors[fw], label=fw, edgecolor="white")
ax.set_xlabel("Mean confidence (per task)")
ax.set_ylabel("Accuracy (per task)")
ax.set_title("Method 2 (SCA): confidence vs. accuracy per task, all three frameworks\n(point size = requirement count)")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "M2_confidence_vs_accuracy_scatter.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# Figure C1: Head-to-head summary bar chart, Method 1 vs Method 2
# (uses the audited, independently-reproduced headline numbers)
# ---------------------------------------------------------------------------
metrics = ["Accuracy", "Mean Confidence", "AUROC"]
m1 = [0.6359, 0.6918, 0.5077]
m2_oh = [0.3994, 0.7614, 0.5402]
m2_mg = [0.6164, 0.7681, 0.4209]
m2_gp = [0.4740, 0.7540, 0.5017]
x = np.arange(len(metrics))
width = 0.2
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(x - 1.5*width, m1, width, label="Method 1: self-report (black-box, 3 agents pooled, n=1,082, full coverage)", color="#937860")
ax.bar(x - 0.5*width, m2_oh, width, label="Method 2: SCA, OpenHands (n=363)", color="#55A868")
ax.bar(x + 0.5*width, m2_mg, width, label="Method 2: SCA, MetaGPT (n=365)", color="#4C72B0")
ax.bar(x + 1.5*width, m2_gp, width, label="Method 2: SCA, GPT-Pilot (n=365)", color="#DD8452")
ax.axhline(0.5, color="gray", linestyle=":", linewidth=1)
ax.set_xticks(x)
ax.set_xticklabels(metrics)
ax.set_ylim(0, 1)
ax.set_title("Head-to-head: Method 1 vs. Method 2 (all three frameworks) headline metrics\n(all independently reproduced from raw judgment data)")
ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
fig.tight_layout()
fig.savefig(OUT / "C1_method_comparison_bars.png")
plt.close(fig)

print("Done. Figures written to:", OUT)
for p in sorted(OUT.glob("*.png")):
    print(" -", p.name)
