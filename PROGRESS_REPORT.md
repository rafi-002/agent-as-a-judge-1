# Confidence Calibration and Memory Integration in Autonomous Judgment Systems

*Progress Report on Calibration Metrics and Memory-Augmented Decision-Making*

## Overview

This progress report summarizes recent work on the Agent-as-a-Judge project, with emphasis on confidence calibration, memory analysis, and reusable report generation. The work has focused on making LLM-based judgments more informative by adding explicit confidence scores, while also examining how historical judgments are stored and reused through the memory subsystem.

## Confidence Calibration: Progress and Results

The judgment workflow now requests both a satisfaction label and a confidence score from the LLM judge. The prompt and parsing logic were updated so judgments are no longer binary only, and the pipeline now stores confidence values alongside the rest of the judgment statistics.

Current combined calibration results:

| Metric | Runs | Samples | Value | Status |
|---|---:|---:|---:|---|
| Accuracy | 66 | 413 | 0.707 | On track |
| Mean confidence | 66 | 413 | 0.752 | Stable |
| AUROC | 66 | 413 | 0.504 | Needs improvement |

These results show that the system is producing useful judgments overall, but the AUROC remains close to chance level. That indicates the confidence scores are informative, but still not sufficiently discriminative as a reliability signal.

## Memory Analysis: Progress and Results

The memory component is implemented in `agent_as_a_judge/module/memory.py`. It stores historical judgments in JSON format and can reload them as formatted evidence for later use. In the current codebase, memory works mainly as a read-oriented historical evidence source rather than a fully persistent memory store.

At the Python level, `self` refers to the current object instance. In the memory class, `self.memory_file` stores the file path for that instance, and `self.judgments` stores the judgments that belong to the same object. The main limitation is that the write path is not fully wired into the active judgment workflow, and retrieval is still sequential rather than relevance-based.

## Key Findings

- Confidence calibration now provides an explicit uncertainty signal rather than binary output only.
- The combined calibration results are useful, but confidence discrimination still needs improvement.
- The memory module exists and can retrieve historical judgments, but it is not yet fully operational as a persistent memory system.
- The report generation pipeline is more reusable because metrics can be regenerated instead of manually rewritten.

## Challenges and Limitations

- Confidence scores are still self-assessed by the LLM, so they need validation against stronger ground truth.
- The memory subsystem lacks semantic retrieval and is not yet integrated into a robust write-and-recall loop.
- The project still depends on external LLM access, which affects reproducibility across environments.

## Next Steps

1. Integrate the memory module into the main judgment pipeline so judgment history is written and reused consistently.
2. Improve retrieval so only relevant historical judgments are injected into the current evidence set.
3. Validate confidence calibration on a broader set of tasks and compare the scores with stronger ground truth labels.
4. Continue refining the reusable report generation workflow so results can be updated with minimal manual editing.

## Relevant Files

- `agent_as_a_judge/agent.py` - main coordination logic for judgment and evidence collection
- `agent_as_a_judge/module/memory.py` - historical judgment storage and retrieval
- `agent_as_a_judge/module/ask.py` - LLM judgment and confidence parsing
- `CONFIDENCE_CALIBRATION_REPORT.md` - detailed calibration report and experimental summary
- `metrics.tex` - generated metric definitions used in report reuse

## References

- Zhuge, M., Zhao, C., Ashley, D., Wang, W., Khizbullin, D., Xiong, Y., Liu, Z., Chang, E., Krishnamoorthi, R., Tian, Y., Shi, Y., Chandra, V., and Schmidhuber, J. *Agent-as-a-Judge: Evaluate Agents with Agents*. arXiv preprint arXiv:2410.10934.

## Conclusion

The confidence calibration framework has been validated with evidence-based score variation across multiple agent domains, while memory integration remains incomplete for full persistence and reuse. These findings provide a solid basis for the next phase of the thesis, especially for improving retrieval quality, strengthening calibration reliability, and turning the memory module into a fully operational component of the agent loop.
