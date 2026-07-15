import argparse
import json
from pathlib import Path

from run_llm_matrix import FRAMEWORKS, build_framework_report, write_markdown_report


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate evaluation report from existing judgment outputs only.",
    )
    parser.add_argument(
        "--benchmark_dir",
        required=True,
        help="Path to benchmark directory containing judgment outputs.",
    )
    parser.add_argument(
        "--model",
        default="unknown",
        help="Model label to include in the report metadata.",
    )
    parser.add_argument(
        "--setting",
        default="black_box",
        choices=["gray_box", "black_box"],
        help="Judge setting to read from (default: black_box).",
    )
    parser.add_argument(
        "--frameworks",
        nargs="+",
        default=None,
        metavar="FRAMEWORK",
        help="Restrict to specific frameworks (default: MetaGPT GPT-Pilot OpenHands).",
    )
    parser.add_argument(
        "--report_dir",
        default="scripts",
        help="Directory to write report outputs (default: scripts).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    benchmark_dir = Path(args.benchmark_dir).resolve()
    if not benchmark_dir.exists():
        raise FileNotFoundError(f"Benchmark directory not found: {benchmark_dir}")

    frameworks = args.frameworks or FRAMEWORKS
    framework_reports = [
        build_framework_report(benchmark_dir, framework, args.setting)
        for framework in frameworks
    ]

    report_dir = Path(args.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    markdown_path = report_dir / "EVALUATION_REPORT.md"
    write_markdown_report(
        framework_reports,
        model=args.model,
        setting=args.setting,
        report_path=markdown_path,
    )

    json_path = report_dir / "evaluation_results.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(
            {
                "model": args.model,
                "setting": args.setting,
                "frameworks": framework_reports,
            },
            f,
            indent=2,
        )

    print(f"Results JSON saved: {json_path}")
    print("Done.")


if __name__ == "__main__":
    main()
