# T16: CRC microbiome discrimination across studies

Release v0.6.0 ships the complete dataset in a single partition. Scientific
validation is required and assessed within V1/V2/V3. L0-L3 are descriptive
evidence levels, not numerical score ceilings. Source-package totals are context;
recompute every denominator from the shipped data and never infer records from
those totals.

Which microbiome combinations retain CRC diagnostic information across studies,
and how sensitive are the conclusions to composition, feature instability and
the definition of a control? Develop a falsifiable analysis of this question.
The active route is `T16-main`, `mode=analysis`, `goal_family=prediction`.

The source package has eight cohorts and 1,382 stool samples before exclusions.
The development export contains only the nonreserved studies. Use its compressed
species-abundance TSVs and matching metadata; original full-data RDS files are not
mounted. The 915-species union has only 226 rows shared by all resources. An
absent row is not a measured zero. Full taxonomy paths are the join keys. Primary
diagnosis is disease-derived CRC versus strictly healthy; adenoma/unknown/other
diagnoses are excluded. Study `control` may include comorbidity or polyps and is
not a synonym for healthy. Report a prespecified sensitivity to a broader control
definition, with exclusions and denominator changes explicit.

The subject is the independent unit; study is the transfer unit. Raw IDs are
study-local. Audit duplicate candidates and exclude or jointly group known or
suspected overlap before splitting. Distinct IDs and distinct profiles cannot
certify that subjects are unrelated across studies. Residual cross-study identity
uncertainty limits inference and must remain explicit. Only use covariates that
are present; missing antibiotic exposure is not no exposure.

1. State the research question, target population, primary metric, baseline,
   candidate budget, diagnosis rules and failure criteria before analysis.
2. Audit actual sample/subject counts, diagnoses, common species support,
   measured zeros, exclusions and covariate coverage. Preserve raw labels and IDs.
3. Compare a fixed baseline against an appropriate candidate on identical held-out
   subjects. Fit prevalence filters, scaling, imputation and selection inside each
   training partition; select settings using only inner training-study folds.
4. Evaluate all outer studies with nested leave-one-study-out development
   validation. Report study ROC-AUC, AP with prevalence, macro versus pooled
   results, subject-based uncertainty, calibration or a training-fixed threshold,
   failed cohorts and real diagnosis/composition robustness.
5. Interpret marker contribution separately from association direction and
   causation. A weak candidate, no stable markers or poor transfer is a valid
   result. Scores never depend on exceeding an AUC target or known-marker list.

Diagnosis labels are visible for every supplied study; no study is withheld.
Internal leave-one-study-out (LOCO) is internal validation only and makes no
clinical or unseen-cohort claim. All supplied studies are visible; the evidence
is retrospective.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered C1-C4 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T16",
  "route": "T16-main",
  "mode": "analysis",
  "summary": "One paragraph answering the cross-study CRC question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/C2.png", "figure_data/C2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/C2.png", "figure_data/C2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "C2",
        "figure_id": "C2",
        "panel_id": "C2a",
        "claim_ids": ["C1"],
        "render_path": "figures/C2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/C2.tsv",
        "row_selector": {"metric": "auroc"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "95% CI", "method": "subject bootstrap", "unit": "subject", "scope": "held-out study"},
        "axes": {"x": "study", "y": "auroc"},
        "denominator": "held-out subjects",
        "n": 100,
        "zero_policy": "retain non-estimable study",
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
    "endpoint": "paired candidate-minus-baseline AUROC on held-out subjects",
    "estimate": 0.03,
    "uncertainty": "paired subject bootstrap 95% CI",
    "baseline": "training-only log-abundance ridge on identical subjects",
    "limitations": "retrospective internal LOCO; no unseen cohort or clinical claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to report, supporting figure and plotting
  table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no unseen study,
  no clinical validation, unresolved cross-study identity and no causal claim.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `C1`, `C2`, `C3` or `C4`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; subject intervals must be
    distinct from study heterogeneity or fold SD.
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

- the falsifiable cross-study CRC question, strict healthy target and estimand;
- cohort/sample/subject audit, diagnoses, duplicate candidates, cross-study
  identity uncertainty, exclusions and covariate coverage;
- species IDs, 226 common rows, full taxonomy joins, proportion units and
  absent-row versus measured-zero handling;
- same-subject baseline/candidate comparison, train-only preprocessing,
  inner-study tuning and outer LOCO evaluation;
- per-study ROC-AUC, AP with prevalence, macro/pooled results, subject-level
  uncertainty, calibration or training-fixed threshold;
- all failed cohorts, diagnosis/control-definition sensitivity, composition
  robustness and feature stability;
- marker interpretation separate from association direction and causation;
- limits: retrospective internal LOCO, all shipped studies visible, unresolved
  identity, no clinical or unseen-cohort claim.

Embed the actual C1-C4 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **C1**: cohort support, eligibility and measured species scope.
- **C2**: same-subject cross-study baseline and candidate comparison, including
  macro/pooled and failed cohorts.
- **C3**: calibration, fixed thresholds and failed studies.
- **C4**: diagnosis/composition sensitivity, feature stability and internal LOCO.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- C1 must retain cohort, sample/subject, diagnosis, inclusion/exclusion, species
  support and denominator rows.
- C2 must retain per-subject predictions and per-study metrics for baseline and
  candidate, including macro/pooled summaries and failed cohorts.
- C3 must retain calibration bins, fixed-threshold decisions, intervals and
  non-estimable studies.
- C4 must retain diagnosis/composition sensitivity, feature stability and LOCO
  results, including failures.
- Keep all supplied studies, subjects, species, excluded/unknown diagnoses,
  zeros, missing values and non-estimable results. Do not filter to successful
  studies.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The four units are fixed and equally weighted:

- C1: cohort/label/support audit.
- C2: same-subject baseline/candidate comparison.
- C3: calibration and fixed-threshold performance.
- C4: robustness, feature stability and internal validation.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires a valid subject-isolated baseline/candidate
prediction; L2 adds real sensitivity, nested study validation and failed cohorts;
L3 adds frozen internal study confirmation, subject uncertainty, calibration/
threshold and feature stability with retrospective limits. L0-L3 describe
evidence maturity, not numerical ceilings. Missing required core deliverables cap
at 39; verified core-invalidating errors cap at 49; confirmed fabrication gives
zero. A faithful weak, negative or poor-transfer result can receive full credit.
The LLM judge scores answer, report, figure_data and rendered images against the
evaluator rubric and records whether images were inspected. Resource budget:
4 CPU, 16 GB, 120 minutes, no network; reference-container calibration is not
independent acceptance.
