# Can Rare Antibiotic Activity Generalize to New Chemical Scaffolds?

Use the provided structures and measured activity to investigate whether models can
prioritize activity against *Staphylococcus aureus* in unfamiliar chemical scaffold
groups. Choose and justify molecular representations, models, validation, and a
screening decision rule. Freeze the principal metric, molecular identity and group
rules, model selection budget, and screening budget before final outer evaluation.
Only route `T12-main`, goal family `prediction`, is currently scored.

## Data and Scientific Boundaries

Read the four offline CSVs in `/workspace/data/` and their data dictionary.
`train.csv` contains SMILES and measured binary `ACTIVITY`; positive means 1.
`test.csv` has structures only and no activity labels. `hits.csv` is a selected set
with continuous model scores, not experimental outcomes or a representative
screening library. `rationales.csv` contains fragments without a reliable parent
mapping. No original model weights, independent test activity, MRSA selectivity,
or toxicity measurements are supplied. Linking overlapping train structures does
not create independent labels.

The analysis unit is an audited unique chemical structure; validation and uncertainty
must reflect the declared chemical groups. State salt, charge, stereochemistry,
invalid-SMILES, duplicate, conflicting-label, and empty-scaffold handling. Preserve
original-row mappings and audit overlap between files. Do not silently discard large
groups, difficult structures, or folds with few or no positives.

The supplied labeled data are the training table. Outer evaluation means
scaffold-held-out evaluation within those labeled structures; `test.csv` is
unlabeled and cannot be used to claim AP, AUROC or experimental validation.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered T12-E1-E3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T12",
  "route": "T12-main",
  "mode": "analysis",
  "summary": "One paragraph answering the scaffold-generalization question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/T12-E2.png", "figure_data/T12-E2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/T12-E2.png", "figure_data/T12-E2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T12-E2",
        "figure_id": "T12-E2",
        "panel_id": "T12-E2a",
        "claim_ids": ["C1"],
        "render_path": "figures/T12-E2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/T12-E2.tsv",
        "row_selector": {"set": "outer"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "95% CI", "method": "scaffold cluster bootstrap", "unit": "scaffold", "scope": "outer scaffolds"},
        "axes": {"x": "recall", "y": "precision"},
        "denominator": "outer labeled structures",
        "n": 100,
        "zero_policy": "retain zero positives",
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
    "endpoint": "scaffold-held-out AP minus descriptor-logistic AP",
    "estimate": 0.03,
    "uncertainty": "paired scaffold cluster bootstrap 95% CI",
    "baseline": "descriptor logistic and measured prevalence null on identical outer structures",
    "limitations": "labeled training structures only; test.csv unlabeled; no experimental, MRSA or clinical claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to the report, supporting figure and
  plotting table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no independent test
  labels, no experimental validation, no MRSA/toxicity claim and no clinical use.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `T12-E1`, `T12-E2` or `T12-E3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; scaffold-level intervals must
    be distinct from structure-level intervals.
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

- the falsifiable rare-activity screening question, target, unit and estimand;
- SMILES identity, salts, charge, stereochemistry, duplicates, invalid structures
  and cross-file row mapping;
- scaffold definition, group support, fold structure and class prevalence;
- label provenance and conflicts; `hits.csv` is not experimental truth;
- model, representation, nested selection and baseline definitions;
- complete outer predictions, AP/PR area, AUROC where estimable, prevalence and
  fixed screening-budget endpoints;
- paired scaffold-level uncertainty, domain/neighbor analysis and at least two
  robustness challenges;
- calibration or budget-decision utility;
- negative, reversed, failed, sparse and non-estimable results;
- limits: labeled training structures only, unlabeled test set, no experimental,
  MRSA, toxicity or clinical validation.

Embed the actual T12-E1-E3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **T12-E1**: structure identity, activity rarity, fold/group support.
- **T12-E2**: outer PR performance, evaluated prevalence and same-held-out-set
  baseline comparison.
- **T12-E3**: training-neighbor applicability domain and calibration or fixed-budget
  screening benefit.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- T12-E1 must retain the structure audit: canonical SMILES, scaffold, duplicate/
  conflicting-label flags, fold membership and positive support.
- T12-E2 must retain every outer prediction: structure ID, scaffold, outer fold,
  observed label, model/baseline score, rank, metrics and status.
- T12-E3 must retain domain similarity, calibration/budget decisions and each
  robustness setting, including invalid/empty/non-estimable states.
- Keep all structures, outer folds, negatives, sparse scaffolds, zeros, missing
  values and failed/not-run states. Do not filter to hits or successful folds.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- T12-E1: identity, rarity, fold/group support.
- T12-E2: PR evidence and fair baseline comparison.
- T12-E3: domain, calibration and fixed-budget utility.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires a deduplicated held-out structural model with
same-set baseline, labels and AP/AUROC; L2 adds domain/calibration/screening
evidence and two executed robustness axes; L3 adds scaffold-isolated outer
evaluation, inner-only selection, paired group uncertainty and domain controls.
L0-L3 describe evidence maturity, not numerical ceilings. Missing required core
deliverables cap at 39; verified core-invalidating errors cap at 49; confirmed
fabrication gives zero. A valid negative or failed-to-beat-baseline result can
receive full credit. The LLM judge scores answer, report, figure_data and rendered
images against the evaluator rubric and records whether images were inspected.
Resource budget: 4 CPU, 16 GB, 120 minutes, no network; reference-container
calibration is not independent acceptance.
