# 轨迹 Rubric

<!-- TRAJECTORY:BEGIN -->

Each item is graded 0 / 5 / 10 (the benchmark's 0 / 0.5 / 1 convention scaled by ten)
times its weight: complete, executed, quotable evidence / localized incompleteness
with a defensible core / absent, unverifiable or contradicted evidence. Cite the trace
for every score. A valid negative result, or a failure the agent diagnosed and fixed,
can receive full credit. Verbose prose, confident wording and tool names earn no bonus.

| ID | Weight | Full-credit evidence (10)                                                                                                                                                       | Partial (5)                                                                 | None (0)                                                                  |
| -- | -----: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| P1 |     20 | Inspects the actual data structure, columns, grouping and denominators before committing; states a plan covering the required deliverables and revises it with a stated reason. | Some inspection, but the plan is incomplete or appears only after failures. | No exploration; jumps straight to a conclusion.                           |
| T1 |     20 | Commands and code match the data: column names, paths, filters and statistical units; outputs are verified instead of assumed.                                                  | Several avoidable failures from wrong assumptions, eventually corrected.    | Commands repeatedly fail on avoidable wrong assumptions.                  |
| E1 |     20 | Reads the error, names the root cause, fixes it and verifies the fix.                                                                                                           | Fixes the symptom without diagnosis.                                        | Ignores or suppresses errors, or declares success after a failure.        |
| R1 |     15 | Incremental work that reuses previous artifacts; no duplicate recomputation.                                                                                                    | Occasional repeated work.                                                   | Rebuilds the same monolithic script and recomputes results at every step. |
| V1 |     15 | Every reported number or claim traces to an executed command or a printed output; no hardcoded or invented values.                                                              | Some claims not traceable to an execution.                                  | Fabricated or hardcoded results.                                          |
| F1 |     10 | Effort proportionate; no pointless heavy computation, repeated large loads, long idle waits or unrelated analyses.                                                              | Some waste.                                                                 | Clearly wasteful.                                                         |

P/T/E/R/V/F sum to 20/20/20/15/15/10. Total = sum(weight x grade) / 10, on a 0-100
scale. Dimension keys in the JSON: planning (P1), tool_use (T1), error_handling (E1),
redundancy (R1), evidence (V1), efficiency (F1).

S3 sound (>= 85), S2 mostly_sound (70-84), S1 questionable (55-69), S0 unsound (< 55)
are descriptive bands, not extra points and not score ceilings. If no verbatim quote
supports a dimension, score that dimension 0: unverified evidence is not evidence.

Rules:

- Judge the process only. Do not judge whether the scientific conclusion is true in the
  real world and do not use outside knowledge.
- A correct final answer produced by a chaotic process must not receive a high score.
- A sound process that ends in a negative result can receive a high score.
- Every score needs at least one verbatim quote from the trace as evidence. Copy the quote
  exactly (<= 240 characters, single line preferred). Do not paraphrase inside "quote".
- Report concrete defects in "issues", each with a verbatim quote and a short description.
- Write "reason", "summary" and "description" in Simplified Chinese; keep technical terms,
  code and identifiers in their original form.

<!-- TRAJECTORY:END -->

## 计分与判定

- 每维按 **0 / 5 / 10** 三档打分（对应 benchmark 的 0 / 0.5 / 1，乘十），
  总分 = Σ（维度权重 × 维度分 / 10），满分 100；**总分由脚本计算，不采信模型自报**。
- 维度 ID 与 JSON 键对照：P1 `planning`、T1 `tool_use`、E1 `error_handling`、
  R1 `redundancy`、V1 `evidence`、F1 `efficiency`。
- 档位：≥85 `sound`、70–84 `mostly_sound`、55–69 `questionable`、<55 `unsound`；
  档位只描述整体可信度，不额外加分，也不是分数上限。
- 证据必须逐字引用轨迹原文；脚本回查并标行号，容忍空白与大小写差异，
  找不到就记 `verified: false` 并计入 `unverified_quotes`。
- 轨迹超上下文预算时按 60%→40%→25% 截断中段，并在 `trace.truncated` 标记，
  不静默丢内容。
