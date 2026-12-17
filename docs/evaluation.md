# Evaluation protocol

Keep `evaluation/` outside the agent workspace. The outcome and trace reviews are independent. Neither a dry run nor a structural check yields a science score. The paper used `gpt-6.1-sol` for grading. A different provider, image policy, task export, or model can change the results. This portable tool uses the public answer-only rubrics and is not a historical re-execution service.

## Outcome

For a completed study, set `SUB` to the submission directory. The preview reads local files only. Markdown and HTML reports work with the standard library. For PDF text extraction install `pypdf`; use a PDF with selectable text.

```bash
SUB=runs/trial-T19/workspace/submission
python3 bench.py check T19 --submission "$SUB"
python3 bench.py judge T19 --submission "$SUB" --out runs/t19-preview --dry-run
```

The new output directory contains the system message, review prompt and `evaluation.json`. The preview reports the number of attachable images and missing artifacts, with `final_score: null`. It does not embed image bytes in the text preview. Inspect `prompt.txt` and the actual images. The shared task protocol previews at most 32 top-level TSV/CSV/TXT plotting tables (8,000 characters each), a bounded report and up to 512,000 characters of combined submission text. Tables should be placed directly in `figure_data/`. For visual calls, use at most eight panel entries referencing PNG/JPEG files of at most 4,000,000 bytes each. If an image cannot be attached, the live path stops rather than claiming to have inspected it. A request with images is not proof the provider inspected all pixels.

**Live review is optional and can incur costs.** Only use a trusted, authorized HTTPS service with a multimodal model, Chat Completions and JSON-mode support. Review the data-use terms and redact private information before sharing anything. The live command transmits the rubric, submission text, table previews and panel images. Set `OPENAI_API_KEY` privately in the evaluator environment. `JUDGE_URL` is the API base including the version path, not the full completions endpoint. Supply a new output path on each invocation.

```bash
python3 bench.py judge T19 --submission "$SUB" --out runs/t19-live \
    --live --base-url "$JUDGE_URL" --model "$JUDGE_MODEL"
```

Offline replay uses the saved **raw review** for this exact task and bundle, not an agent answer, summary score or processed evaluation. Keep the review paired with its original inputs and verify provenance before comparing outcomes. Replay performs no API call and is not an independent review.

```bash
python3 bench.py judge T19 --submission "$SUB" --out runs/t19-replay \
    --review runs/t19-live/review.json
```

The response schema is in the generated prompt. It covers all `criteria`, each unit's `figures` grades, booleans for each `tiers` requirement, `errors` flags, and `fabrication` plus evidence. Invalid or incomplete grade schemas must be corrected or reviewed, not interpreted as zero. The checker is stricter than the evaluator: preflight requires a complete submission, while the evaluator can assess a partial submission with a parseable task-matched `answer.json` and apply applicable missing-artifact caps. A failure to parse or contact a provider is **not** a scientific failure.

### Scoring

- Research grades are 0, 0.5 or 1 times each item weight. Question, data, analysis, validation, interpretation and reproducibility contribute 10, 15, 30, 25, 10 and 10 raw points. Multiply the total by 0.5.
- Each required figure unit has eight grades. Weights are F1=8, F2=7, F3=6, S1=6, S2=6, U1=5, A1=7 and A2=5. Average unit totals within the task. Multiple panels do not increase a unit's weight.
- Sum both contributions. Cap at 39 for missing core artifacts and 49 for confirmed core-invalidating errors, taking the smaller applicable cap. Confirmed fabrication with evidence yields zero. The original T11–T20 contract explicitly checks `scientific_validation` fields; use each task's actual prompt.
- Tiers are cumulative: L0, L1 (valid primary analysis), L2 (also robustness), L3 (also confirmation). Tiers do not cap the number. A strict pass requires at least 70, L2 or L3, no confirmed core error, and no fabrication. Use unrounded numbers for decisions.
- For all-task `Score20`, divide by 20 and count missing or invalid deliveries as zero. Also report the number delivered and the conditional mean over valid submissions. Do not infer grades for a failed judging service. Use the task-level `evaluation.json` as the score record.

## Process and resources

Use the full native action trace, not just a final answer. The command adapter's combined stdout/stderr may not be a complete trace. Preview without network access:

```bash
python3 evaluation/trajectory.py --task-dir tasks/T19 --task-id T19 \
    --trajectory "$TRACE" --out-dir runs/t19-trace-preview --dry-run
```

For an authorized live review, omit `--dry-run`, use a fresh `--out-dir`, and supply `--model "$JUDGE_MODEL" --base-url "$JUDGE_URL"` with the API key in the environment. This sends trace text to the provider. The [trajectory rubric](../evaluation/trajectory_RUBRIC.md) defines the six dimensions and their weights. An unsupported grade gets zero if no cited passage can be verified. A matching quotation is not a guarantee of correct interpretation. Report process quality separately from outcome, time, turns and token counts.
