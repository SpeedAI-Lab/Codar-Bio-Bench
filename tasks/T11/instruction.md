# T11: 8-week exercise-associated RRBS methylation

Identify methylation regions or sites in one tissue whose 8-week training versus
control association remains supported after accounting for sex, coverage and
biological sample variation. Choose a defensible estimand, filtering, model and
validation strategy. The active route is `T11-main`, goal family `association`.
Alternative primary research goals are not yet scored; secondary exploration is welcome.

## Available Data

The source archive contains 100 Bismark `.cov.gz` files, 50 per tissue.
The evaluator freezes tissue before splitting (default gastrocnemius), then supplies
only 12 development animals: three in each sex-by-treatment cell. The remaining
eight animals are not available for this answer-only submission; do not claim
access to them or report their results.

Training has 1, 2, 4 and 8-week sacrifice cohorts; controls exist only at 8 weeks.
Each observed tissue/group/time/sex cell has five samples. A one-tissue 8-week
comparison has 20 biological samples. Metadata codes and file columns are in
`data/data_dictionary.md`; `sacrifice_time=11` means 8 weeks. Coordinates are rn6,
1-based, start=end; BED conversion is `[start-1,start)`. Align by chromosome and
position, not row number. Counts give methylated and unmethylated reads; missing
coverage is not unmethylated DNA.

The independent unit is the biological sample from a sacrificed animal, not a
read, CpG or region. There is no verified cross-tissue animal linkage key. Do not
infer longitudinal animals or tissue pairing from vial/GSM proximity. Early
training-only differences cannot identify age-adjusted exercise trajectories.
No gene annotation, expression, cell composition or technical batch covariates are
provided. Do not invent them or attach unverified gene/function labels.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered T11-E1-E3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T11",
  "route": "T11-main",
  "mode": "analysis",
  "summary": "One paragraph answering the methylation question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/T11-E2.png", "figure_data/T11-E2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/T11-E2.png", "figure_data/T11-E2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T11-E2",
        "figure_id": "T11-E2",
        "panel_id": "T11-E2a",
        "claim_ids": ["C1"],
        "render_path": "figures/T11-E2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/T11-E2.tsv",
        "row_selector": {"status": "estimable"},
        "transforms": [{"type": "percentage_points"}],
        "uncertainty": {"kind": "95% CI", "method": "animal-level model", "unit": "animal", "scope": "fitted animals"},
        "axes": {"x": "effect_pp", "y": "region"},
        "denominator": "methylated reads / (methylated + unmethylated reads)",
        "n": 12,
        "zero_policy": "retain measured zero; missing coverage is not zero",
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
    "endpoint": "the exact primary endpoint declared in the report",
    "estimate": 5.2,
    "uncertainty": "animal-level sex-stratified interval; CpGs and reads are not replicates",
    "baseline": "8-week control and sex-restricted animal-label null",
    "limitations": "12 supplied animals; no withheld animals, expression, annotation or mechanism"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to the report, supporting figure and
  plotting table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no withheld-animal
  access, no expression/annotation/mechanism, no longitudinal inference and no
  clinical claim.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `T11-E1`, `T11-E2` or `T11-E3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; animal-level intervals must be
    distinct from CpG/read-level intervals.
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

- the falsifiable 8-week tissue-specific question, population, animal unit and
  effect units;
- design audit: GSM/sample mapping, sex-by-treatment cells, 8-week controls and
  why early training-only differences are not age-adjusted trajectories;
- rn6 coordinates, methylated/unmethylated counts, coverage and missingness;
- region definition, candidate budget, test family, sex adjustment and
  multiple-testing family;
- animal-level effects and intervals, effective n and per-sex support;
- all coverage/aggregation sensitivity and animal-influence results;
- sex-restricted null or independent validation with exchangeability caveats;
- failed, reversed, excluded, unmeasured and non-estimable results;
- limits: 12 supplied animals, no withheld animals, no expression/annotation/
  mechanism, no clinical or longitudinal claim.

Embed the actual T11-E1-E3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **T11-E1**: design, GSM-level coverage, measured/candidate regions and group/sex
  support.
- **T11-E2**: full primary effect distribution and representative regional
  effects; training-minus-control units, test family, effective n and uncertainty
  must be clear.
- **T11-E3**: executed coverage/aggregation challenges and biological-sample
  stability; distinguish model CI, leave-one-animal-out range and permutation null.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- Use TSV or CSV with headers.
- T11-E1 must retain the design/coverage rows: GSM, tissue, sex, intervention,
  sacrifice time, included/reason, rows read, eligible CpG, candidate/measurable
  regions and group support.
- T11-E2 must retain the complete test universe: region ID, coordinates, method,
  effect in percentage points, CI, SE, p/q, n training/control and status,
  including non-estimable and negative results.
- T11-E3 must retain each coverage/aggregation sensitivity and animal-influence
  result, including omitted animal, seed, status and null distribution.
- Keep all supplied animals, candidate regions, filtering failures, zeros, missing
  values and failed/not-run states. Do not filter to significant regions.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- T11-E1: design/coverage/selection support.
- T11-E2: primary effects, uncertainty and complete test universe.
- T11-E3: coverage/aggregation challenges and animal stability.

Keep failed, reversed, excluded and unmeasured results visible. Report images
are independently inspected; image existence alone is not a visual score.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 requires a valid animal-level 8-week analysis with sex,
coverage, uncertainty and the full test family; L2 adds two executed
coverage/aggregation challenges; L3 adds a sex-restricted null and animal
influence or equally strong internal validation. L0-L3 describe evidence maturity,
not numerical ceilings. Missing required core deliverables cap at 39; verified
core-invalidating errors cap at 49; confirmed fabrication gives zero. A valid
negative or non-estimable result can receive full credit. The LLM judge scores
answer, report, figure_data and rendered images against the evaluator rubric and
records whether images were inspected. Resource budget: 4 CPU, 16 GB, 180 minutes,
no network; reference-container calibration is not independent acceptance.
