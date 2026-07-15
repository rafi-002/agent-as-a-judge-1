import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional


DEFAULT_AGENTS = ["OpenHands", "MetaGPT", "GPT-Pilot"]
DEFAULT_PLANNING_BY_SETTING = {
    "black_box": "efficient (no planning)",
    "gray_box": "comprehensive (no planning)",
}


def parse_task_num(name: str) -> int:
    """Parse the leading task number from a task file/folder stem."""
    match = re.match(r"^(\d+)_", name)
    if not match:
        raise ValueError(f"Cannot parse task number from '{name}'")
    return int(match.group(1))


def sorted_instance_files(instance_dir: Path) -> List[Path]:
    def key_fn(path: Path) -> int:
        return parse_task_num(path.stem)

    candidates = [p for p in instance_dir.glob("*.json") if p.is_file()]
    return sorted(candidates, key=key_fn)


def py_env_with_repo(repo_root: Path) -> Dict[str, str]:
    env = os.environ.copy()
    current = env.get("PYTHONPATH", "")
    root_str = str(repo_root)
    env["PYTHONPATH"] = f"{root_str}{os.pathsep}{current}" if current else root_str
    return env


def load_generator_config(path: Optional[Path]) -> Dict[str, str]:
    if path is None:
        return {}
    if not path.exists():
        raise FileNotFoundError(f"Generator config not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Generator config must be a JSON object mapping agent -> command template")

    result: Dict[str, str] = {}
    for key, value in data.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise ValueError("Generator config entries must be string to string mappings")
        result[key] = value
    return result


def build_generation_command(template: str, context: Dict[str, str]) -> str:
    try:
        return template.format(**context)
    except KeyError as exc:
        raise ValueError(f"Unknown placeholder in generator template: {exc}") from exc


def run_shell_command(
    command: str,
    repo_root: Path,
    env: Dict[str, str],
    dry_run: bool,
) -> int:
    print(f"  generate cmd: {command}")
    if dry_run:
        return 0
    result = subprocess.run(command, cwd=repo_root, env=env, shell=True, check=False)
    return result.returncode


def run_task(
    repo_root: Path,
    benchmark_dir: Path,
    developer_agent: str,
    setting: str,
    planning: str,
    task_number: int,
) -> int:
    cmd = [
        sys.executable,
        "scripts/run_aaaj.py",
        "--developer_agent",
        developer_agent,
        "--setting",
        setting,
        "--planning",
        planning,
        "--benchmark_dir",
        str(benchmark_dir),
        "--task_number",
        str(task_number),
    ]
    result = subprocess.run(cmd, cwd=repo_root, env=py_env_with_repo(repo_root), check=False)
    return result.returncode


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Run remaining tasks across frameworks. Optionally generate missing framework "
            "workspaces first, then run Agent-as-a-Judge."
        )
    )
    parser.add_argument(
        "--benchmark_dir",
        type=str,
        default="benchmark",
        help="Path to benchmark folder (default: benchmark)",
    )
    parser.add_argument(
        "--developer_agents",
        nargs="+",
        default=DEFAULT_AGENTS,
        help="Developer frameworks to process (default: OpenHands MetaGPT GPT-Pilot)",
    )
    parser.add_argument(
        "--setting",
        type=str,
        default="black_box",
        choices=["black_box", "gray_box"],
        help="Judgment setting (default: black_box)",
    )
    parser.add_argument(
        "--planning",
        type=str,
        choices=["planning", "comprehensive (no planning)", "efficient (no planning)"],
        help="Planning mode for run_aaaj.py. If omitted, set automatically by setting.",
    )
    parser.add_argument(
        "--max_tasks_per_agent",
        type=int,
        help="Optional cap on number of remaining tasks to run for each agent.",
    )
    parser.add_argument(
        "--generate_missing",
        action="store_true",
        help="Attempt to generate missing framework workspaces before judging.",
    )
    parser.add_argument(
        "--generator_config",
        type=str,
        help=(
            "Path to JSON mapping framework name to a command template used to generate "
            "a missing workspace for one task."
        ),
    )
    parser.add_argument(
        "--stop_on_generate_failure",
        action="store_true",
        help="Stop immediately if workspace generation fails for any task.",
    )
    parser.add_argument(
        "--stop_on_judge_failure",
        action="store_true",
        help="Stop immediately if judging fails for any task.",
    )
    parser.add_argument(
        "--dry_run",
        action="store_true",
        help="Only print what would run, without executing.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    benchmark_dir = Path(args.benchmark_dir)
    if not benchmark_dir.is_absolute():
        benchmark_dir = (repo_root / benchmark_dir).resolve()

    planning = args.planning or DEFAULT_PLANNING_BY_SETTING[args.setting]
    generator_config = load_generator_config(Path(args.generator_config)) if args.generator_config else {}
    env = py_env_with_repo(repo_root)

    instance_dir = benchmark_dir / "devai" / "instances"
    all_instances = sorted_instance_files(instance_dir)

    total_candidates = 0
    total_already_judged = 0
    total_generated_ok = 0
    total_generated_fail = 0
    total_judged_ok = 0
    total_judged_fail = 0
    total_skipped_missing_workspace = 0

    print("=== Remaining Task Discovery ===")
    print(f"Benchmark dir: {benchmark_dir}")
    print(f"Setting: {args.setting}")
    print(f"Planning: {planning}")
    print(f"Agents: {', '.join(args.developer_agents)}")
    print(f"Generate missing: {args.generate_missing}")
    if args.generator_config:
        print(f"Generator config: {args.generator_config}")

    for agent in args.developer_agents:
        workspace_dir = benchmark_dir / "workspaces" / agent
        judge_dir = benchmark_dir / "judgment" / agent / "agent_as_a_judge" / args.setting
        trajectory_dir = benchmark_dir / "trajectories" / agent
        judge_dir.mkdir(parents=True, exist_ok=True)

        existing_judged = 0
        missing_workspace_count = 0
        runnable_count = 0

        candidates: List[Path] = []
        for instance_file in all_instances:
            judgment_file = judge_dir / instance_file.name
            workspace = workspace_dir / instance_file.stem
            if judgment_file.exists():
                existing_judged += 1
                continue
            candidates.append(instance_file)
            if workspace.exists():
                runnable_count += 1
            else:
                missing_workspace_count += 1

        print("\n---")
        print(f"Agent: {agent}")
        print(f"Already judged: {existing_judged}")
        print(f"Missing workspace: {missing_workspace_count}")
        print(f"Remaining runnable: {runnable_count}")

        if args.max_tasks_per_agent is not None:
            candidates = candidates[: args.max_tasks_per_agent]

        total_candidates += len(candidates)
        total_already_judged += existing_judged

        if not candidates:
            continue

        print("\n=== Processing agent: {0} ===".format(agent))
        template = generator_config.get(agent)

        for task_file in candidates:
            task_name = task_file.stem
            task_number = parse_task_num(task_name)
            judgment_file = judge_dir / task_file.name
            workspace = workspace_dir / task_name
            trajectory_file = trajectory_dir / f"{task_name}.json"

            if judgment_file.exists():
                continue

            if not workspace.exists():
                if args.generate_missing and template:
                    context = {
                        "agent": agent,
                        "developer_agent": agent,
                        "task_name": task_name,
                        "task_number": str(task_number),
                        "instance_file": str(task_file),
                        "benchmark_dir": str(benchmark_dir),
                        "workspace_dir": str(workspace_dir),
                        "workspace_path": str(workspace),
                        "trajectory_path": str(trajectory_file),
                        "setting": args.setting,
                    }
                    command = build_generation_command(template, context)
                    print(f"Generate missing workspace: {agent} / {task_name}")
                    code = run_shell_command(command, repo_root=repo_root, env=env, dry_run=args.dry_run)
                    if code == 0:
                        if args.dry_run or workspace.exists():
                            total_generated_ok += 1
                        else:
                            total_generated_fail += 1
                            print(
                                f"Generation command finished but workspace still missing: {workspace}"
                            )
                            if args.stop_on_generate_failure:
                                raise SystemExit(1)
                    else:
                        total_generated_fail += 1
                        print(f"Generation failed ({code}): {agent} / {task_name}")
                        if args.stop_on_generate_failure:
                            raise SystemExit(1)
                        continue
                else:
                    total_skipped_missing_workspace += 1
                    if args.generate_missing and not template:
                        print(
                            f"Skip missing workspace (no generator template for {agent}): {task_name}"
                        )
                    continue

            if not args.dry_run and not workspace.exists():
                total_skipped_missing_workspace += 1
                print(f"Skip judging, workspace still missing: {workspace}")
                continue

            print(f"Run judge: {agent} task {task_number} ({task_name})")
            if args.dry_run:
                total_judged_ok += 1
                continue

            code = run_task(
                repo_root=repo_root,
                benchmark_dir=benchmark_dir,
                developer_agent=agent,
                setting=args.setting,
                planning=planning,
                task_number=task_number,
            )
            if code == 0:
                total_judged_ok += 1
            else:
                total_judged_fail += 1
                print(f"Judging failed ({code}): {agent} / {task_name}")
                if args.stop_on_judge_failure:
                    raise SystemExit(1)

    print("\n=== Run Summary ===")
    print(f"Candidates (not yet judged): {total_candidates}")
    print(f"Already judged (pre-existing): {total_already_judged}")
    print(f"Generated workspaces: {total_generated_ok}")
    print(f"Generation failures: {total_generated_fail}")
    print(f"Judged successfully: {total_judged_ok}")
    print(f"Judging failures: {total_judged_fail}")
    print(f"Skipped (missing workspace): {total_skipped_missing_workspace}")
    if args.dry_run:
        print("Dry run enabled. No commands were executed.")

    if total_generated_fail > 0 or total_judged_fail > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
