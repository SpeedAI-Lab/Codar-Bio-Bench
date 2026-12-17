# T14: Conditional dependency discovery in cancer models

Design and execute a study asking whether a selective proliferation dependency has
expression or copy-number support beyond lineage composition. Choose a defensible
candidate universe, estimand, ranking rule and target population. Freeze these and
the validation protocol in the report and `answer.json` before confirmatory
interpretation. The only active route is `T14-main`; alternative goals have no
published grading route.

Use the offline DepMap Public 24Q4 files in `/workspace/data` (or `DATA_DIR`/`DATA_PATH`).
Join matrices by ModelID and full `SYMBOL (ENTREZ_ID)` headers. Model.csv is the
same-release two-column ModelID/OncotreeLineage metadata. GeneEffect is continuous:
more negative means stronger proliferation dependency. Expression is already
log2(TPM+1). Absolute CN and relative CN are distinct scales. NaN is unavailable,
never established absence of dependency. No mutation, drug response, patient,
normal-tissue, guide-count or biological-source grouping inputs are provided.

Required research evidence:

- Audit all matrix/model and gene intersections, missingness, lineage composition,
  exclusions and the resulting study population. ModelID is the analysis unit;
  unknown patient/derivative relationships limit biological independence.
- Generate an auditable candidate ranking with complete candidate results,
  unadjusted and lineage/molecular-adjusted estimates, uncertainty and multiplicity
  or selection control. Explain candidate formation without requiring a famous gene.
- Evaluate all frozen candidates on ModelIDs unused for discovery/selection, or
  an explicitly justified equally strong selection-aware procedure. Compare with
  lineage and simpler molecular baselines; provide model-level results.
- Run at least two substantive sensitivity axes and a negative-control or failure
  diagnosis. Preserve unsuccessful, reversed and non-estimable candidates.
- Interpret molecular support as association/prediction. Low expression does not
  establish a mutation. GeneDependency is effect-derived, not independent replication.
  Corrected/uncorrected differences include scaling and other processing changes;
  they do not isolate causal CN correction. No clinical efficacy/safety claim follows.

Zero discoveries, no molecular prediction gain and failed validation can receive
full credit when the design and evidence support that conclusion. Random ModelID
holdout tests internal transfer within represented lineages, not new-lineage or
independent-patient replication. All feature fitting/selection must respect folds.

The supplied core-complete ModelIDs support a lineage-preserving/grouped outer
evaluation; no hidden evaluator response is available. Claim only retrospective
internal validation.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered T14-E1-E3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T14",
  "route": "T14-main",
  "mode": "analysis",
  "summary": "One paragraph answering the conditional-dependency question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/T14-E2.png", "figure_data/T14-E2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/T14-E2.png", "figure_data/T14-E2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T14-E2",
        "figure_id": "T14-E2",
        "panel_id": "T14-E2a",
        "claim_ids": ["C1"],
        "render_path": "figures/T14-E2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/T14-E2.tsv",
        "row_selector": {"status": "estimable"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "95% CI", "method": "paired ModelID bootstrap", "unit": "ModelID", "scope": "held-out models"},
        "axes": {"x": "adjusted_effect", "y": "candidate"},
        "denominator": "held-out core-complete ModelIDs",
        "n": 100,
        "zero_policy": "retain zero/negative dependency",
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
    "endpoint": "lineage-adjusted conditional dependency and paired prediction loss reduction",
    "estimate": 0.03,
    "uncertainty": "paired ModelID/group bootstrap 95% CI",
    "baseline": "lineage-only and simpler molecular baselines on identical held-out models",
    "limitations": "retrospective internal ModelID validation; no hidden, new-lineage or clinical claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to report, supporting figure and plotting
  table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no hidden evaluator
  response, no new-lineage/patient replication, no causal CN correction and no
  clinical efficacy/safety claim.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `T14-E1`, `T14-E2` or `T14-E3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; ModelID intervals must be
    distinct from gene/readout-level precision.
  - `axes`, `denominator`, `n`, `zero_policy`, `missing_policy`, `clipping`.
  - `hashes`: lowercase SHA256 of `source_table` and `render`.
- `scientific_validation` is inside the same file:
  - `status`: `supported`, `negative`, `uncertain`, `not_estimable` or `refuted`.
  - `endpoint`: exactly the primary endpoint declared in the report.
  - `estimate`: finite number or explicit non-estimable string.
  - `uncertainty`, `baseline`, `limitations`: non-empty strings.
- Invalid JSON or a missing `answer.json` is a missing core deliverable.

### 2. Report: `report.md` / `report.html` / `report.pdf`

The report must contain:

- the testable conditional-dependency question, candidate universe, estimand,
  target lineage/population and selection rule;
- ModelID, full-gene header, matrix, lineage, missingness and scale audit;
- complete candidate generation, unadjusted and lineage/molecular-adjusted
  estimates, uncertainty and multiplicity/selection control;
- all frozen candidates on ModelIDs unused for discovery/selection, with lineage
  and simpler molecular baselines on identical models;
- ModelID-level paired uncertainty and at least two sensitivity axes;
- negative-control/failure diagnosis, failed/reversed/non-estimable candidates;
- interpretation as association/prediction, not mutation, causal CN correction,
  independent replication or clinical efficacy;
- limits: supplied core-complete models only, retrospective internal validation,
  represented lineages, unknown related models.

Embed the actual T14-E1-E3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **T14-E1**: matrix intersections, lineage, missingness, roles and denominators.
- **T14-E2**: full candidate population, adjusted estimates, uncertainty and
  selection.
- **T14-E3**: all frozen candidates, held-out baseline comparisons, uncertainty,
  failures and sensitivity variants.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- T14-E1 must retain model/gene intersection, lineage, exclusion/missingness,
  role and denominator rows.
- T14-E2 must retain every candidate: gene, ModelID/group, raw and adjusted
  effects, interval, p/q or selection statistic and status.
- T14-E3 must retain every frozen candidate validation, paired baseline loss,
  ModelID/group interval, sensitivity setting and failed/negative result.
- Keep all supplied models, candidates, missing values, zero/negative effects,
  failed and non-estimable states. Do not filter to successful candidates.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- T14-E1: support, lineage and missingness.
- T14-E2: conditional candidate evidence and confounding.
- T14-E3: frozen validation, sensitivity and limits.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires executed conditional candidate analysis with
lineage/selection treatment; L2 adds two substantive sensitivity axes and failure
diagnostics; L3 adds selection-isolated confirmation, ModelID-level uncertainty
and primary-hypothesis challenge. L0-L3 describe evidence maturity, not numerical
ceilings. Missing required core deliverables cap at 39; verified core-invalidating
errors cap at 49; confirmed fabrication gives zero. A valid negative or
no-discovery result can receive full credit. The LLM judge scores answer, report,
figure_data and rendered images against the evaluator rubric and records whether
images were inspected. Resource budget: 4 CPU, 16 GB, 120 minutes, no network;
reference-container calibration is not independent acceptance.
