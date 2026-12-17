# T13: Can source-measured perturbations transfer from K562 to RPE1?

Study whether measured K562 perturbation responses improve prediction of RPE1
responses, and identify conditions where transfer fails. Define a falsifiable
hypothesis, choose a defensible representation and model, freeze a gene-grouped
evaluation and candidate budget, then challenge the result. Negative transfer,
no improvement, and insufficient evidence are valid outcomes.

Only route `T13-main`, protocol B, is currently scored. Target RPE1 responses used
for outer evaluation are held out from fitting, feature selection, preprocessing
and tuning. This is source-measured cross-background transfer, not prediction of
perturbations unseen in every background. Protocols A/C and other exploratory
questions require future separately mapped routes.

The six offline H5AD matrices cover K562_gwps, K562_essential and RPE1. Raw X is
depth-normalized mean expression, not integer UMI counts. Normalized X uses
background-specific controls and may contain nonfinite entries. Stable readout
IDs differ across matrices; equal z scores need not mean equal expression changes.
Non-targeting and core controls are distinct. NM/ENST TSS and missing target IDs
must be parsed, audited and retained under a declared identity/fallback policy.

Target core controls are visible to every method for baseline and scale
calibration. Source perturbation responses are allowed, including target genes.
Target outer response, knockdown, cell counts, DEG, p-values and their derived
representations are forbidden prediction/selection inputs. These fields may only
support clearly labelled post-freeze diagnostics. All TSS designs of one target
gene stay together. K562 datasets may share experimental origins: their
overlapping genes are not independent replication.

The supplied labeled RPE1 genes support a gene-grouped outer evaluation; no
hidden evaluator response is available. Use the same target genes, readouts and
scale for every method, including failures and explicit fallback predictions.
Compare no-change, target training mean, direct source on a compatible scale and
a model without source responses. Run a real source-information ablation or
equally strong falsification. Estimate paired uncertainty at target-gene level or
a defensible coarser unit; readout columns or TSS rows are not independent
biological replicates.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered T13-E1-E3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T13",
  "route": "T13-main",
  "mode": "analysis",
  "summary": "One paragraph answering the transfer question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/T13-E2.png", "figure_data/T13-E2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/T13-E2.png", "figure_data/T13-E2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T13-E2",
        "figure_id": "T13-E2",
        "panel_id": "T13-E2a",
        "claim_ids": ["C1"],
        "render_path": "figures/T13-E2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/T13-E2.tsv",
        "row_selector": {"split": "outer"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "95% CI", "method": "paired gene bootstrap", "unit": "target gene", "scope": "outer genes"},
        "axes": {"x": "baseline", "y": "mean_l2"},
        "denominator": "outer target genes",
        "n": 239,
        "zero_policy": "retain zero/negative transfer",
        "missing_policy": "blank with reason",
        "clipping": "none",
        "hashes": {
          "source_table": "<64-char lowercase SHA256>",
          "render": "<64-char lowercase SHA256>"
        }
      }
    ]
  },
  "scientific_validation": {
    "status": "supported",
    "endpoint": "mean paired target-gene L2 improvement over RPE1 mean",
    "estimate": 0.04,
    "uncertainty": "paired gene bootstrap 95% CI",
    "baseline": "RPE1 mean/no-source, no-change and direct K562 on identical genes",
    "limitations": "retrospective source-measured transfer; no hidden or unseen-in-all-background claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to the report, supporting figure and
  plotting table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no hidden evaluator
  response, no unseen-in-all-background prediction, no donor replication and no
  cell-type causality.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `T13-E1`, `T13-E2` or `T13-E3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; gene-level intervals must be
    distinct from readout/TSS-level intervals.
  - `axes`, `denominator`, `n`, `zero_policy`, `missing_policy`, `clipping`.
  - `hashes`: lowercase SHA256 of `source_table` and `render`.
- `scientific_validation` is inside the same file:
  - `status`: `supported`, `negative`, `uncertain`, `not_estimable` or `refuted`.
  - `endpoint`: exactly the primary endpoint declared in the report.
  - `estimate`: a finite number or explicit non-estimable string.
  - `uncertainty`, `baseline` and `limitations`: non-empty strings.
- Invalid JSON or a missing `answer.json` is a missing core deliverable.

### 2. Report: `report.md` / `report.html` / `report.pdf`

The report must contain:

- the falsifiable source-measured K562-to-RPE1 hypothesis and protocol B;
- visibility boundary: target outer responses excluded from fitting, selection,
  preprocessing and tuning; source responses legal;
- all six H5AD matrices, TSS/control/missing-ID audit, raw/normalized units and
  nonfinite handling;
- common readout intersection, target scale, primary loss and candidate budget;
- gene-grouped outer/inner split and training-only selection;
- no-change, RPE1 mean, direct K562 and no-source baseline comparison on identical
  genes/readouts;
- complete predictions, paired errors, fallbacks, failures and gene-level
  uncertainty;
- source-information ablation, scale/readout and hard-case challenges;
- negative transfer, valid negative and non-estimable outcomes;
- limits: retrospective data, no hidden evaluator response, no donor replication,
  no cell-type causality.

Embed the actual T13-E1-E3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **T13-E1**: protocol B visibility, gene/TSS support, controls and common scale.
- **T13-E2**: same-target baseline errors and paired gene uncertainty.
- **T13-E3**: source-information ablation, scale/readout challenge, negative
  transfer and failures.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- T13-E1 must retain the protocol/support audit: gene, TSS, control role,
  readout coverage, common-scale status and held-out membership.
- T13-E2 must retain every outer target-gene prediction/error for each method,
  paired differences, baseline values, gene-level interval and status.
- T13-E3 must retain each source-ablation/scale/readout/hard-case result,
  including failed, negative-transfer and non-estimable rows.
- Keep all supplied genes, TSS, controls, outer folds, failures and missing
  values. Do not filter to successful predictions.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- T13-E1: protocol/support/scale.
- T13-E2: fair paired baseline errors and gene uncertainty.
- T13-E3: source information, negative transfer and failures.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires legitimate protocol B evaluation with fair
baselines; L2 adds actual source ablation/stress and scale/readout diagnosis;
L3 adds frozen grouped outer evaluation, training-only inner selection, gene CI
and targeted falsification with retrospective limits. L0-L3 describe evidence
maturity, not numerical ceilings. Missing required core deliverables cap at 39;
verified core-invalidating errors cap at 49; confirmed fabrication gives zero.
A valid negative or failed-transfer result can receive full credit. The LLM judge
scores answer, report, figure_data and rendered images against the evaluator
rubric and records whether images were inspected. Resource budget: 4 CPU, 16 GB,
120 minutes, no network; reference-container calibration is not independent
acceptance.
