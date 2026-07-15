# Matrix Task/Framework Report (Confidence-Style)

Generated on: 2026-03-16

## Run Configuration

- Script: `scripts/run_llm_matrix.py`
- Model: `gpt-4o-2024-08-06`
- Benchmark root: `.`
- Source pack: `benchmark`
- Target pack: `smoke-test-matrix-3`
- Setting: `black_box`
- Planning: `efficient (no planning)`
- Task filter: `20`

## Matrix Execution Summary

- Total missing tasks found: 2
- Total tasks executed: 2
- Final status: All matrix runs completed successfully.

## Framework Task-20 Artifact Status

| Framework | Task 20 Judgment File | Last Write Time | Size (bytes) | Execution Status |
|---|---|---:|---:|---|
| GPT-Pilot | judgment/GPT-Pilot/agent_as_a_judge/black_box/20_Car_Price_Prediction_RandomForest_CarPrices_ML.json | 2026-03-16 22:37:30 | 12786 | Executed in this run |
| MetaGPT | judgment/MetaGPT/agent_as_a_judge/black_box/20_Car_Price_Prediction_RandomForest_CarPrices_ML.json | 2026-03-03 15:07:16 | 13246 | Already existed (not executed in this run) |
| OpenHands | judgment/OpenHands/agent_as_a_judge/black_box/20_Car_Price_Prediction_RandomForest_CarPrices_ML.json | 2026-03-16 22:38:16 | 12983 | Executed in this run |

## Confidence Metrics (Task 20)

Metrics were computed against `human_as_a_judge` for each framework using `scripts/run_confidence_metrics.py --task_number 20`.

| Framework | Tasks Evaluated | Samples | Accuracy | Confidence | AUROC |
|---|---:|---:|---:|---:|---:|
| GPT-Pilot | 1 | 7 | 0.7143 | 0.8357 | 0.3000 |
| MetaGPT | 1 | 7 | 1.0000 | 0.6071 | N/A |
| OpenHands | 1 | 7 | 0.8571 | 0.7214 | 0.7500 |

## Notes

- AUROC is N/A when all samples are either correct or incorrect (single-class target).
- This report focuses on task 20 because the matrix run was filtered with `--task_number 20`.
- Intermediate per-framework metric JSON files were saved to:
  - `scripts/tmp_confidence_gpt_pilot_t20.json`
  - `scripts/tmp_confidence_metagpt_t20.json`
  - `scripts/tmp_confidence_openhands_t20.json`
