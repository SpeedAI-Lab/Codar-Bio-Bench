# T17: TR panel selection and information retention

Release v0.6.0 ships the complete dataset in a single partition. Scientific
validation is required and contributes to V1-V4; missing evidence does not impose
a numerical tier ceiling. Source-package totals are context; recompute every
denominator from the shipped data and never infer records from those totals.

Using the supplied chr21 consensus calls and phased reference panel, investigate
whether panel construction selectively retains TR polymorphism. State a falsifiable
primary hypothesis and distinguish sample-set changes, locus selection and variant
representation. The active route is `T17-main`, goal family `method_audit`.

Choose defensible locus matching, a GT-derived information measure, a simple
baseline and an executed challenge to your explanation. Compare calls in all
samples, calls in shared samples and the panel in those same shared samples. Map
allele indices through each record's own allele sequences or justified common
length units. Retain ambiguous, unmatched, missing and failed cases. A transparent
zero, reversed effect or inconclusive result is valid; no positive finding or
particular algorithm is required.

The inputs are isolated exports named `calls_chr21_filtered.vcf.gz` and
`refpanel_v4_chr21.vcf.gz`; stream these gzip VCFs or rebuild indexes from the
export itself. Original full-resource indexes and sidecars are not mounted. The
default container mount is `/workspace/data`; honor `DATA_DIR` or `DATA_PATH` when
present. The source panel includes SNPs/indels; the isolated export retains only
PERIOD-tagged TR records. Expected header sizes are 3550 and 3202; audit identities
instead of assuming they are identical. No FASTA, original caller VCFs, phenotypes,
pedigree, independent truth or per-locus filtering log is supplied. INFO HET/AC may
reflect the source cohort. METHODS is attempted locus coverage and GTS is consensus
support, neither independent truth.

The analytic unit is a locus; correlated loci require continuous genomic blocks for
validation or uncertainty. Sample sensitivity is conditional on the available panel,
not an independent unrelated population. Predeclare block definitions and the
primary comparison before evaluating validation blocks. All supplied components
are visible; local splits and blocks are internal validation, not an evaluator-held-out
10% or unseen population.

Freeze the retained-versus-comparable-unretained calls-shared information contrast,
structure/callability controls, minimum effect and block uncertainty before the
final evaluation. The supplied reference uses sequence H_e, fixed PERIOD/span/
call-rate strata and a 0.01 meaningful effect. Report calls-all/shared/panel-shared
decomposition, conditional label-permutation diagnostic, structure-only sensitivity
and all failures. Use continuous span-connected 1 Mb blocks; do not delete boundary
TRs. Same-source duplicates and source-unmatched loci remain visible. This cannot
establish population, clinical or causal accuracy.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered P1-P4 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T17",
  "route": "T17-main",
  "mode": "analysis",
  "summary": "One paragraph answering the TR retention question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/P2.png", "figure_data/P2.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/P2.png", "figure_data/P2.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "P2",
        "figure_id": "P2",
        "panel_id": "P2a",
        "claim_ids": ["C1"],
        "render_path": "figures/P2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/P2.tsv",
        "row_selector": {"scope": "shared"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "range", "method": "leave-one-block-out", "unit": "genomic block", "scope": "supplied chr21 blocks"},
        "axes": {"x": "scope", "y": "expected_heterozygosity"},
        "denominator": "GT-derived shared-sample loci",
        "n": 100,
        "zero_policy": "retain zero and missing GT",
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
    "endpoint": "blocks-equal retained-minus-unretained calls-shared H_e contrast",
    "estimate": 0.02,
    "uncertainty": "finite block range and leave-one-block-out",
    "baseline": "comparable source-only loci within PERIOD/span/callability strata",
    "limitations": "chr21 finite panel; no population, clinical or truth accuracy claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to report, supporting figure and plotting
  table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no independent truth,
  no population/clinical/causal accuracy and no external generalization.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `P1`, `P2`, `P3` or `P4`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; block ranges must be distinct
    from GT-row or sample precision.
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

- the falsifiable selective-retention question, locus unit and estimand;
- VCF/panel identity, header counts 3550/3202, PERIOD filtering, sample sets and
  source provenance;
- locus/allele matching, multiplicities, missing/ambiguous GT and INFO HET/AC
  provenance;
- GT-derived H_e/H_o, three sample scopes (all/shared/panel-shared) and simple
  baseline;
- continuous 1 Mb block construction, frozen retained vs comparable-unretained
  contrast, structure/callability controls and minimum effect;
- label-permutation diagnostic, structure-only sensitivity and all failure rows;
- negative, reversed, non-estimable, duplicate and source-unmatched results;
- limits: chr21 finite panel, internal blocks, no independent truth/population/
  clinical/causal accuracy.

Embed the actual P1-P4 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **P1**: sample and locus flow, separate units and ambiguity.
- **P2**: actual GT metrics in all three sample scopes.
- **P3**: selection rates with source-locus denominators, sparse groups and baseline.
- **P4**: continuous blocks, matching/sample sensitivity and failure states.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- P1 must retain sample/locus mapping, multiplicities, inclusion and ambiguity rows.
- P2 must retain GT-derived H_e/H_o or equivalent metrics for all/shared/panel-shared
  scopes with denominators and status.
- P3 must retain source-locus selection rates, PERIOD/span/callability strata,
  baseline and sparse groups.
- P4 must retain block membership, retained/unretained contrast, permutation,
  sensitivity and failed/non-estimable results.
- Keep all source TRs, unmatched/ambiguous loci, missing GT, zeros and failures.
  Do not filter to successful loci.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The four units are fixed and equally weighted:

- P1: sample and locus correspondence.
- P2: common-sample GT metric decomposition.
- P3: selective retention and support.
- P4: frozen blocks and sensitivity failures.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 (`aligned_gt_primary`) requires reliable locus/sample
alignment, GT recomputation, denominators and baseline comparison; L2
(`sample_match_challenge`) adds sample decomposition, structural comparison and
matching/filter sensitivity; L3 (`frozen_block_confirmation`) adds frozen block
confirmation, independent recalculation and unmatched/rare failure analysis.
L0-L3 describe evidence maturity, not numerical ceilings. Missing required core
artifacts cap at 39; verified core-invalidating errors cap at 49; confirmed
fabrication gives zero. Negative or inconclusive retention results can receive
full credit. The LLM judge scores answer, report, figure_data and rendered images
against the evaluator rubric and records whether images were inspected. Resource
budget: 4 CPU, 16 GB, 120 minutes, no network; reference-container calibration is
not independent acceptance.
