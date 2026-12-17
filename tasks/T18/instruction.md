# T18: What coverage do additional repeat annotations actually add?

The complete annotation set is shipped in a single partition. Scientific
validation is assessed under V1-V3; L0-L3 are qualitative evidence descriptions,
not numerical ceilings. Recompute every denominator from the shipped data, never
historical totals.

Using the three CHM13 v2.0 BED annotations, investigate where composite repeats
and new satellites add nonredundant coverage relative to CenSat, and whether your
interpretation survives reasonable changes in interval definitions and fragmentation.
Define a falsifiable primary question, baseline, effect and failure criterion before
the primary analysis. Route `T18-main`, goal family `method_audit`, is the only
currently scored route. A result of no additional coverage is a valid outcome.

The offline data mount is `/workspace/environment/data` (overridable with DATA_DIR
or DATA_PATH). Its isolated export contains CenSat, composite-repeat and
new-satellite BED files. Audit coordinates, annotation labels, duplicates,
available chromosomes and metadata conflicts. The RPE1 experiment titles for
SRR15035500/01 conflict with their CHM13 sample titles; run count does not establish
biological replication. No reference FASTA, chromosome sizes, mapped signal,
methylation measurements or GRCh38 comparison is supplied. Annotation coverage
cannot establish transcription activity, differential transcription or mapping gain.
FASTQs and ENA metadata are not mounted in this annotation-only release; the title
conflict above is source context, not a newly measured observation.

Use 0-based half-open intervals and a declared, finite observation domain.
Distinguish record counts, length sums, union bp, connected components and incremental
bp. Describe source-specific labels without assuming a shared family ontology.
The validation units are chromosomes or contiguous genomic blocks within this
finite annotation collection, not people, cells, independent experiments or reads.
Do not use maximum annotated coordinates as chromosome lengths.

Choose and execute a defensible comparison with complete difference/intersection
outputs and chromosome/category coverage. Challenge the interpretation with at
least two relevant definition sensitivities. Stronger evidence requires frozen
rules assessed on reserved chromosomes/blocks, an independently implemented
interval calculation and explicit examination of failures. All supplied annotations
are visible; reserved blocks are internal validation, not an evaluator-held-out 10%
or unseen external replication.

The default frozen estimand is added nonredundant bp / all-source observed union bp,
against CenSat, with an operational minimum effect of 0.01. Freeze half-open
coordinates, all source-specific first-underscore prefix categories, source-wise
merge gaps of 0/100 bp and per-record erosion of 0/10 bp. Report category union and
outside-CenSat fraction for each setting; category overlaps are not additive. The
block unit is a contiguous block built from cross-source components guarded by
100 bp, coalesced on a 1 Mb grid without cutting any record or component. Use
all supplied finite blocks; never select blocks by added effect. Rare categories
absent on one side are not estimable there, not dropped. Definition ranges and
block heterogeneity are not population confidence intervals.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Complete human-readable argument |
| `figures/` | Rendered B1-B3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It contains the merged figure
panels in `figures.panels`, and `scientific_validation` in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T18",
  "route": "T18-main",
  "mode": "analysis",
  "summary": "One paragraph answering the annotation-increment question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/B1.png", "figure_data/B1.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/B1.png", "figure_data/B1.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "B1",
        "figure_id": "B1",
        "panel_id": "B1a",
        "claim_ids": ["C1"],
        "render_path": "figures/B1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/B1.tsv",
        "row_selector": {"combination": "all_seven"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "range", "method": "definition sensitivity", "unit": "genomic block", "scope": "supplied CHM13 blocks"},
        "axes": {"x": "combination", "y": "bp"},
        "denominator": "observed all-source union bp",
        "n": 7,
        "zero_policy": "retain zero combinations",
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
    "endpoint": "nonredundant added bp / observed all-source union bp",
    "estimate": 0.02,
    "uncertainty": "range across primary, gap100 and erode10 definitions",
    "baseline": "CenSat union on the same observed domain",
    "limitations": "finite CHM13 annotations; no activity, clinical or population claim"
  }
}
```

Field rules:

- `summary` answers the question directly, not only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to report, supporting figure and plotting
  table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no transcription/
  methylation activity, no population CI, no external replication and no
  whole-genome/clinical claim.
- `figures.report_path` is the submitted report.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `B1`, `B2` or `B3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number.
  - `source_table`: actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: rows and transformations used.
  - `uncertainty`: kind, method, unit and scope; block/definition ranges must be
    distinct from population CI.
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

- the falsifiable nonredundancy question, CenSat baseline, observation domain and
  minimum effect;
- BED coordinates, source labels, duplicates, chromosome coverage, metadata
  conflicts and absent mapped signal;
- interval algebra: union, intersection, difference, seven exclusive combinations,
  record/length/union/component/incremental bp distinctions;
- all chromosome/category results, zeros, denominators and fragmentation;
- two or more definition sensitivities (merge gap/erosion/source categories);
- frozen block validation, independent interval implementation and failures;
- negative, zero, non-estimable, rare-category and unmatched results;
- limits: finite CHM13 annotation collection, no population CI, no activity or
  external replication claim.

Embed the actual B1-B3 renders; do not use placeholders. Numbers, figures,
`figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or an unrelated screenshot.

- **B1**: seven mutually exclusive coverage combinations, source unions and
  incremental bp with explicit denominator.
- **B2**: all chromosomes/source categories, zeros, fractions and fragmentation.
- **B3**: definition settings, block roles/failures and independent differences.

Label axes, units, denominator, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- B1 must retain all seven exclusive combinations, source unions, union bp,
  incremental bp and denominator rows, including zeros.
- B2 must retain chromosome × source-category coverage, record/component counts,
  zeros/fractions and fragmentation rows.
- B3 must retain each definition setting, block membership, independent-check
  result and failed/non-estimable block.
- Keep all supplied annotations, chromosomes, categories, duplicates, zeros,
  missing values and failures. Do not filter to positive increments.
- If a table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- B1: exclusive coverage and increments.
- B2: chromosome/category heterogeneity.
- B3: definition sensitivity, block validation and independent calculation.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 (`valid_primary`) requires correct interval algebra,
meaningful increment, complete chromosome/category analysis and baseline; L2
(`definition_challenges`) adds two executed sensitivities and interval
traceability; L3 (`frozen_blocks`, `independent_intervals`) adds reserved-block
evaluation of frozen rules, independent interval calculation and failure audit.
L0-L3 describe evidence maturity, not numerical ceilings. Missing required core
deliverables cap at 39; verified core-invalidating errors cap at 49; confirmed
fabrication gives zero. A valid zero/no-additional-coverage result can receive
full credit. The LLM judge scores answer, report, figure_data and rendered images
against the evaluator rubric and records whether images were inspected. Resource
budget: 2 CPU, 4 GB, 45 minutes, no network; reference-container calibration is
not independent acceptance.
