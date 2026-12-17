# MGX-MTX pathway relationships in a finite sample matrix

Release v0.6.0 ships the complete input matrix in a single partition. Scientific
validation is required, including independently recomputed endpoints, controls
and sensitivity. L0-L3 describe evidence maturity, not numerical ceilings.
Source-package totals are context; recompute every denominator from the actual
data and never infer records from those totals.

Which relationships between microbial functional potential (MGX) and relative
transcriptional activity (MTX) withstand changes in composition handling,
sparsity and sample influence in the supplied matrices? Develop a falsifiable
question within this objective, choose the candidate universe and estimands,
execute the comparison, and challenge your conclusion with actual alternatives.
The sole scored route is `T15-main`, `goal_family=association`,
`scope=finite_matrix`.

Use the offline files in `/workspace/data` (or the provided data mount). Pair MGX
and MTX by complete identical sample IDs and semantically identical top-level
pathways. Audit every used layer, including nonintersection samples, duplicates,
missingness, constants, zeros, feature types and units. Retain original IDs and
all candidate outcomes, including excluded and non-estimable candidates. Do not
assume that the order of rows or columns matches between files.

The source pairability universe is 734 exact-ID pairs, 904 MGX-only columns and
one MTX-only column. All unpaired columns remain audit-only. The supplied pairs
support an internal finite-matrix evaluation; no evaluator-held-out 10% split or
patient cohort is available. Freeze candidate pathways, direction, minimum
effect, composition/sparsity policies and pairing-disruption control before the
final evaluation. Report a conditional assay-column uncertainty range, never an
independent-patient confidence interval.

There is no reliable patient ID, diagnosis, disease activity, time, treatment or
sampling-site mapping. Sample IDs do not identify independent patients. Do not
truncate IDs to invent subjects, visits or pairs. `hmp2_metadata.tsv` has no header;
its numeric_score and boolean_flag have unverified biological semantics. They are
not diagnosis, quality or severity labels. Original cohort context does not
supply missing labels. The independent patient unit is unknown; the available
analysis unit is an exact-ID paired assay column in a fixed matrix.

MGX/MTX pathway values are relative abundances, HTX values are raw counts and
MBX values are detection signals, not calibrated concentrations. Optional layers
need their own verified pairing. Using all modalities earns no automatic credit.
Use top-level pathway rows without `|`; stratified rows are not independent copies.
Document unclassified/summary rows separately from biological pathways.
Compositional denominators, zero replacement and filtering change estimands. An
RNA/DNA ratio is not a measured transcription rate or metabolic flux.

Deliver an executed main comparison plus at least two substantively different
robustness analyses. Stronger evidence additionally measures sample-column
influence and a real structural negative control such as broken cross-layer
pairing. These diagnose the finite matrix, not patient population significance.
Column bootstrap intervals and random sample splits cannot establish independent
patient uncertainty or generalization. Show which relations remain supported,
become processing-sensitive or have insufficient data under frozen rules. No
stable relations, sign reversals and failed negative controls are valid results.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered T15-E1-E3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T15",
  "route": "T15-main",
  "mode": "analysis",
  "summary": "One paragraph answering the finite-matrix question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/T15-E2.png", "figure_data/T15-E2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/T15-E2.png", "figure_data/T15-E2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T15-E2",
        "figure_id": "T15-E2",
        "panel_id": "T15-E2a",
        "claim_ids": ["C1"],
        "render_path": "figures/T15-E2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/T15-E2.tsv",
        "row_selector": {"status": "estimable"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "range", "method": "paired-column bootstrap", "unit": "assay column", "scope": "supplied exact-ID pairs"},
        "axes": {"x": "rho", "y": "pathway"},
        "denominator": "exact-ID MGX-MTX pairs",
        "n": 734,
        "zero_policy": "retain observed zero; missing is not zero",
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
    "endpoint": "mean signed Spearman MGX-MTX correlation across frozen pathways",
    "estimate": 0.21,
    "uncertainty": "paired-column bootstrap range, conditional on observed matrix",
    "baseline": "broken cross-layer pairing disruptions",
    "limitations": "finite assay matrix; unknown patient repetition; no clinical or causal claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to report, supporting figure and
  plotting table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no patient ID,
  diagnosis, treatment, time, causality, flux/rate or clinical generalization.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `T15-E1`, `T15-E2` or `T15-E3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; assay-column ranges must be
    distinct from patient/independent-sample intervals.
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

- the identifiable finite-matrix question, candidate universe, estimand and
  alternative explanation;
- exact-ID MGX/MTX pairing, nonintersection columns, duplicates, missingness,
  constants, zeros, feature types and units;
- the finite matrix scope, 734 exact-ID pairs, 904 MGX-only and one MTX-only
  column, with unpaired columns audit-only;
- relative abundance / raw count / detection-signal meanings and why RNA/DNA is
  not flux or transcription rate;
- candidate pathways, direction, minimum effect, zero/constant policy,
  composition denominator and selection rule;
- executed main comparison, at least two substantive robustness analyses,
  assay-column influence and a broken-pairing structural control;
- all candidates, negative, reversed, excluded and non-estimable results;
- limits: unknown patient repetition, finite matrix, no clinical, causal,
  temporal, flux or patient-generalization claim.

Embed the actual T15-E1-E3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **T15-E1**: pairability, assay units and support.
- **T15-E2**: all-candidate MGX-MTX relationships and composition/sparsity meaning.
- **T15-E3**: processing sensitivity, sample-column influence and structural control.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- T15-E1 must retain pair/column IDs, layer, pathway, unit, support, inclusion
  and missingness rows.
- T15-E2 must retain all candidate pathways: MGX/MTX values or summaries,
  denominator, rho/effect, range, support and status.
- T15-E3 must retain each composition/zero/sparsity sensitivity, sample-column
  influence result and broken-pairing control, including failures.
- Keep all supplied pairs, candidates, zeros, missing, non-estimable and failed
  results. Do not filter to significant pathways.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- T15-E1: pairability, units and support.
- T15-E2: all-candidate relationships and composition/sparsity meaning.
- T15-E3: sensitivity, influence and structural control.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires a valid full-candidate finite-matrix comparison
with correct IDs, representation, support and units; L2 adds two substantive
processing/sparsity challenges; L3 adds sample influence, structural control,
frozen evidence classes and explicit unknown patient repetition. L0-L3 describe
evidence maturity, not numerical ceilings. Missing required core deliverables cap
at 39; verified core-invalidating errors cap at 49; confirmed fabrication gives
zero. A valid negative, no-stable-relation or failed-control result can receive
full credit. The LLM judge scores answer, report, figure_data and rendered images
against the evaluator rubric and records whether images were inspected. Resource
budget: 4 CPU, 16 GB, 120 minutes, no network; reference-container calibration is
not independent acceptance.
