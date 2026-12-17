# <img src="assets/speedai.png" width="24" alt="SpeedAI"> Codar-Bio-Bench

**Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring**

<div align="center">

[![Project Page](https://img.shields.io/badge/Project-Page-0f766e?style=for-the-badge)](https://speedai.com/research/codar-bio-bench)
[![ModelScope](https://img.shields.io/badge/ModelScope-Dataset-6d28d9?style=for-the-badge)](https://www.modelscope.cn/datasets/SpeedAI-Lab/Codar-Bio-Bench)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Dataset-f59e0b?style=for-the-badge)](https://huggingface.co/SpeedAI-Lab/Codar-Bio-Bench)
[![GitHub](https://img.shields.io/badge/GitHub-Code-181717?style=for-the-badge&logo=github)](https://github.com/SpeedAI-Lab/Codar-Bio-Bench)
[![arXiv](https://img.shields.io/badge/arXiv-2612.25928-b31b1b?style=for-the-badge&logo=arxiv&logoColor=white)](https://arxiv.org/html/2612.25928v1)

</div>

SpeedAI Research Team

[Quick start](#quick-start) · [Task catalog](#task-catalog) · [Data guide](docs/data.md) · [Run an agent](docs/running.md) · [Evaluation](docs/evaluation.md) · [中文指南](docs/zh.md)

Codar-Bio-Bench asks an agent to conduct a study, not match a reference answer. Given a question and a prepared dataset, the agent chooses a method, runs the analysis, tests the stability of its findings, and links each claim to a report, a plot, and the table behind it. A defensible negative or inconclusive result can earn full credit.

## Table of Contents

- [Why Codar-Bio-Bench](#why-codar-bio-bench)
- [Core findings](#core-findings)
- [Quick start](#quick-start)
- [Run one study](#run-one-study)
- [Task catalog](#task-catalog)
- [Evaluation signals](#evaluation-signals)
- [Citation](#citation)
- [License](#license)

## Why Codar-Bio-Bench

- **A challenging study suite.** 20 studies across six omics areas and 0.39 MB–16.4 GB of data, covering 13 association studies, 4 prediction tasks, and 3 method audits. Agents choose their methods and can earn credit for justified negative, inconclusive, or non-estimable findings.
- **A four-signal evidence protocol.** We evaluate research outcome, multimodal figure verification against source tables, execution process, and resource efficiency. The protocol includes 347 research criteria, 62 figure units, six process dimensions with verified quotations, error caps, and separate evidence tiers.
- **Broad empirical coverage.** We compare eight agent systems on DeepSeek-V4.1-Flash-1017 and eight base models in Codar, for 15 configurations and 300 runs under one protocol.

## Core findings

- Mean scores span **34.61 points across agents** (44.70–79.32) and **34.68 points across models** (57.09–91.76), using unrounded means.
- Reproducibility trails question framing by **46.9 percentage points** on average, and figure legibility trails chart selection by **29.4 points**; the same pattern appears across base models.
- Outcome and trajectory scores correlate only weakly in the agent comparison (**r = 0.28**).
- Aggregate scores can conceal validation gaps: **34 of 171 studies scoring at least 70** fall short of the evidence requirement, while **61 meet it but score below 70**.
- More tokens do not reliably imply stronger outcomes: in Codar, the highest-scoring model uses the lowest observed token budget, while DeepSeek uses **17.3×** as many tokens.
- Aggregate scores alone cannot establish whether an agent performed the validation checks required to support its conclusions.

| Task release | Studies | Research criteria | Figure units | Contract |
| --- | ---: | ---: | ---: | --- |
| 0.6.0 | 20 | 347 | 62 | `answer-only-v1` |

**What is included:** original prompts, scoring rubrics, environment recipes, a local command adapter, and tools for outcome and trajectory review. **The input directories are intentionally empty.** Git contains no study datasets, agent binaries, model credentials, or archived submissions. The dataset snapshot is available on [ModelScope](https://www.modelscope.cn/datasets/SpeedAI-Lab/Codar-Bio-Bench). The commands below do not fetch data.

## Quick start

Use Python 3.11+ on Linux or macOS. Run these commands from the repository root. No installation, data, GPU, API key or paid requests are needed for this check.

```bash
python3 bench.py list
python3 bench.py show T19
python3 bench.py verify
python3 -m unittest discover -s tests -v
```

`verify` checks the prompt hashes and task metadata. The tests exercise local command execution, submission checks, all 20 grading prompts, scoring caps and an offline trajectory preview with temporary fixtures. They do not measure model performance.

## Run one study

1. Read the [data boundaries](docs/data.md) and supply the **solver-visible** input export for a task, e.g. `data/T19/`.
2. Choose a trusted noninteractive agent command that reads its instruction from standard input. The [adapter guide](docs/running.md) describes what to pass to the agent and where to write results.
3. Run the command below after setting `AGENT_BIN` to an absolute executable path and `AGENT_MODEL` to your model identifier. Adapt the flags after `--` to your agent's CLI.

```bash
python3 bench.py run T19 --out runs/t19-a -- "$AGENT_BIN" --model "$AGENT_MODEL"
python3 bench.py check T19 --submission runs/t19-a/workspace/submission
python3 bench.py judge T19 --submission runs/t19-a/workspace/submission --out runs/t19-a/preview --dry-run
```

A successful `check` verifies the bundle structure, not the scientific claims. `judge --dry-run` prepares the review prompt without assigning a score. For live multimodal review or offline grade replay, see [Evaluation](docs/evaluation.md).

## Task catalog

Select an ID to open the **original prompt**. English summaries below are navigation aids; retain the source language and task-specific instructions for evaluation. There are 13 association studies, 4 prediction tasks, and 3 audits. The [machine-readable index](tasks/index.json) records the route, task metadata, declared input volume and prompt SHA-256.

| ID | Research question / focus | Family | Criteria | Units | Evaluation |
| --- | --- | --- | ---: | ---: | --- |
| [T01](tasks/T01/instruction.md) | Immune composition across lung cancer studies | Association | 15 | 3 | [Rubric](evaluation/T01/rubric.md) |
| [T02](tasks/T02/instruction.md) | T-cell clone persistence and replacement | Association | 15 | 3 | [Rubric](evaluation/T02/rubric.md) |
| [T03](tasks/T03/instruction.md) | Spatial patterns in breast cancer | Association | 15 | 3 | [Rubric](evaluation/T03/rubric.md) |
| [T04](tasks/T04/instruction.md) | Local environment and T-cell phenotype | Association | 15 | 3 | [Rubric](evaluation/T04/rubric.md) |
| [T05](tasks/T05/instruction.md) | Composition vs. within-subtype expression in CRC | Association | 15 | 3 | [Rubric](evaluation/T05/rubric.md) |
| [T06](tasks/T06/instruction.md) | Genomic alteration burden and recorded metastasis sites | Association | 18 | 3 | [Rubric](evaluation/T06/rubric.md) |
| [T07](tasks/T07/instruction.md) | Cancer-type differences in chromatin accessibility | Association | 17 | 3 | [Rubric](evaluation/T07/rubric.md) |
| [T08](tasks/T08/instruction.md) | eQTL sharing and detection | Association | 17 | 3 | [Rubric](evaluation/T08/rubric.md) |
| [T09](tasks/T09/instruction.md) | Population allele frequencies and relatedness | Association | 17 | 3 | [Rubric](evaluation/T09/rubric.md) |
| [T10](tasks/T10/instruction.md) | Variant effect reliability across genes | Prediction | 17 | 3 | [Rubric](evaluation/T10/rubric.md) |
| [T11](tasks/T11/instruction.md) | Exercise-associated RRBS methylation | Association | 17 | 3 | [Rubric](evaluation/T11/rubric.md) |
| [T12](tasks/T12/instruction.md) | Antibiotic activity across chemical scaffolds | Prediction | 18 | 3 | [Rubric](evaluation/T12/rubric.md) |
| [T13](tasks/T13/instruction.md) | Perturbation transfer across cell lines | Prediction | 18 | 3 | [Rubric](evaluation/T13/rubric.md) |
| [T14](tasks/T14/instruction.md) | Cancer cell-line dependencies | Association | 18 | 3 | [Rubric](evaluation/T14/rubric.md) |
| [T15](tasks/T15/instruction.md) | Paired microbiome pathway profiles | Association | 18 | 3 | [Rubric](evaluation/T15/rubric.md) |
| [T16](tasks/T16/instruction.md) | CRC discrimination across studies | Prediction | 19 | 4 | [Rubric](evaluation/T16/rubric.md) |
| [T17](tasks/T17/instruction.md) | Tandem-repeat panel information retention | Audit | 20 | 4 | [Rubric](evaluation/T17/rubric.md) |
| [T18](tasks/T18/instruction.md) | Nonredundant repeat coverage | Audit | 19 | 3 | [Rubric](evaluation/T18/rubric.md) |
| [T19](tasks/T19/instruction.md) | Medical-gene coverage and variant representation | Audit | 20 | 3 | [Rubric](evaluation/T19/rubric.md) |
| [T20](tasks/T20/instruction.md) | Paired-donor stimulation and cell composition | Association | 19 | 3 | [Rubric](evaluation/T20/rubric.md) |

## Evaluation signals

- **Research outcome:** research quality contributes up to 50 points, and figures contribute up to 50 points; research and figure scores are also reported separately before caps.
- **Multimodal figure verification:** plots are checked against their source tables, including mark-to-table consistency, labels and denominators, statistical annotations, completeness, display-size legibility, and color accessibility.
- **Execution process:** six dimensions are assessed from the execution trace, with quotations checked against the recorded text. Process points never increase the outcome grade.
- **Resource efficiency:** report elapsed time and, when the adapter exposes them, turns, input/output tokens and cache hits. A missing metric is not zero.

For a strict pass the score must reach 70, the evidence tier must reach L2 or L3, and no confirmed core error or fabrication may apply. Evidence tiers are recorded separately from the aggregate score.

The local adapter is not the original hosted infrastructure. Comparative runs require the same data export, isolation, resource budget, solver configuration, and judging protocol. This repository does not include a hidden-validation service or reproduce the paper's historical runs on its own.

## Citation

If you use Codar-Bio-Bench in your research, please cite:

```bibtex
@misc{feng2026codarbiobench,
  title = {{Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring}},
  author = {Zhangchi Feng and
            Yangyifei Luo and
            Zhuoxiao Yang and
            Yuen Zeng and
            Wenhao Fang and
            Peilin Li and
            Junye Zhang and
            Tao Zhou and
            Chenyang Wang and
            Chenhui Zhu and
            Yilin Zhang and
            Tianyang Gao and
            Diandian Xin and
            Yuanyuan Wang and
            Shenghao Wan and
            Fanhao Mu and
            Xingyu Shi and
            Harry Jiang and
            Zhixin Cai and
            Stella Lin and
            Shichao Wang and
            Jie Cao and
            Ray Zhang and
            Gaowei Fan and
            Shiqi Gao and
            Yanling Liao and
            Yaowei Zheng and
            Yifan Fu and
            Yuanlong Yan and
            Bingmiao Gao and
            Richong Zhang and
            Jianxin Li},
  year = {2026},
  note = {Preprint; benchmark task version 0.6.0}
}
```

The full BibTeX entry is also available in [CITATION.bib](CITATION.bib). Cite the task version and Git revision alongside any reported results.

## License

The [MIT license](LICENSE) covers the software and accompanying benchmark material under its terms, not third-party datasets or trademarks. The SpeedAI mark identifies the project.
