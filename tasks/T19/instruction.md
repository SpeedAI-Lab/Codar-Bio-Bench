# T19: Medical-gene benchmark coverage and representation blind spots

Scientific validation is required for every submission and contributes to the
existing V criteria, not a numerical tier gate. Source-package totals are context;
recompute denominators from each isolated export. L0-L3 describe evidence maturity.

Does global coverage conceal poorly evaluable genes or event categories in this
HG002 CMRG benchmark? Define a falsifiable primary question within this coverage
and representation audit, choose your baseline and analysis, execute challenges
to your conclusion, and deliver reproducible evidence for all target regions.

The offline input is GRCh38 CMRG v1.00: 273 target-gene intervals, small-variant
and SV truth VCFs, paired confident-region BEDs and usage documentation. Default
input mount is `/workspace/data`; write to `/workspace/submission`. There is one
individual, no query VCF, FASTA, reads, BAM, clinical outcome or population sample.
Only route `T19-main`, goal family `method_audit`, mode `analysis` is open.
Caller precision/recall/F1 and haplotype-equivalence evaluation are unsupported.

Use genes as functional labels and nonoverlapping genomic blocks when assessing
regional influence. Overlapping gene rows are not independent observations.
Compare gene-equal coverage with coverage over the union of target bases, retain
zero/low coverage and rank weaknesses using measured coverage or boundary facts.
Compare reasonable event definitions and disclose coordinate, ALT, genotype,
insertion and star-allele semantics. Coverage and variant density are not detection
performance. Unbenchmarked sequence is unknown, not known homozygous reference.

Choose methods and failure criteria yourself. The evaluation requires an actual
primary comparison and at least two sensitivity categories among weighting,
boundary and representation for L2. L3 additionally requires frozen evaluation
rules tested on held-out chromosomes or disjoint blocks, an independent interval
or event implementation, and representation-invariance tests. All inputs are
shipped; held-out/disjoint-block checks are internal isolation checks, not an
external cohort. Overlapping genes move together; both BEDs and both VCFs are
synchronized. A local lock is not independent isolation. An unchanged ranking, no
boundary difference or failed hypothesis is valid evidence. The finite gene
collection needs no artificial population confidence intervals.

## Deliverables

Submit only these four items; no additional files are evaluated:

| Deliverable | Purpose |
|---|---|
| `answer.json` | Machine-readable conclusions, figure index and scientific validation |
| `report.md` / `report.html` / `report.pdf` | Human-readable complete argument |
| `figures/` | Rendered G1-G3 panels |
| `figure_data/` | Actual plotting tables used to draw the panels |

All paths are relative to the submission root; absolute paths, `..` and symlinks
are not accepted. `artifacts` lists files, not directories.

### 1. `answer.json`

`answer.json` is the only machine-readable answer. It merges the old answer and
figure-manifest content: each figure panel is described in `figures.panels`, and
`scientific_validation` is a top-level object in the same file.

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T19",
  "route": "T19-main",
  "mode": "analysis",
  "summary": "One paragraph answering the audit question",
  "claims": [
    {
      "claim_id": "C1",
      "text": "Claim text",
      "evidence": ["report.md", "figures/G1.png", "figure_data/G1.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/G1.png", "figure_data/G1.tsv"],
  "limitations": ["What cannot be concluded"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "G1",
        "figure_id": "G1",
        "panel_id": "G1a",
        "claim_ids": ["C1"],
        "render_path": "figures/G1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/G1.tsv",
        "row_selector": {"weighting": "union_bp"},
        "transforms": [{"type": "identity"}],
        "uncertainty": {"kind": "none", "method": "complete finite target set", "unit": "gene", "scope": "all 273 target genes"},
        "axes": {"x": "coverage_fraction", "y": "gene"},
        "denominator": "union_bp",
        "n": 273,
        "zero_policy": "retain observed zero coverage",
        "missing_policy": "blank with reason in figure_data",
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
    "endpoint": "the exact primary audit endpoint declared in the report",
    "estimate": 0.12,
    "uncertainty": "finite-set estimate and connected-block influence envelope, not a population CI",
    "baseline": "gene-equal coverage and original VCF anchor evaluability",
    "limitations": "one HG002 sample; unknown outside BED; no caller performance claim"
  }
}
```

Field rules:

- `summary` answers the question directly; do not write only "see report".
- `claims[]` has a unique `claim_id`, `text` and existing relative `evidence`
  paths. Every positive claim must point to the report, the supporting figure and
  the plotting table.
- `artifacts` lists actual report, figure and `figure_data` files.
- `limitations` states what cannot be concluded, including no causality, no
  population inference, no caller performance and no haplotype equivalence.
- `figures.report_path` is the report actually submitted.
- `figures.panels[]` is the merged figure manifest. Each panel records:
  - `unit_id`: `G1`, `G2` or `G3`.
  - `figure_id` + `panel_id`: unique within the unit.
  - `claim_ids`: references to top-level claims.
  - `render_path`: an existing static figure under `figures/`.
  - `report_location`: section or figure number in the report.
  - `source_table`: the actual plotting table under `figure_data/`.
  - `row_selector` / `transforms`: which rows and transformations were used.
  - `uncertainty`: kind, method, unit and scope; use `none` only for a complete
    finite-set census with an explanation.
  - `axes`, `denominator`, `n`, `zero_policy`, `missing_policy`, `clipping`.
  - `hashes`: lowercase SHA256 of `source_table` and `render`; no code hash is
    required because no code is submitted.
- `scientific_validation` is inside this same file, not a separate document:
  - `status`: `supported`, `negative`, `uncertain`, `not_estimable` or `refuted`.
  - `endpoint`: exactly the primary endpoint declared in the report.
  - `estimate`: a finite number or an explicit non-estimable string.
  - `uncertainty`, `baseline` and `limitations`: non-empty strings.
- Invalid JSON or a missing `answer.json` is a missing core deliverable.

### 2. Report: `report.md` / `report.html` / `report.pdf`

The report is the human-readable argument and must contain:

- the falsifiable question, target population, independent unit and endpoint;
- HG002 / GRCh38 / CMRG v1.00 identity and the actual input scope;
- VCF/BED pairing, BED 0-based half-open versus VCF 1-based coordinates, ALT,
  genotype, insertion and star-allele semantics;
- how overlapping genes were handled with nonoverlapping blocks;
- gene-equal and union-bp denominators, zero/low coverage, missing and unknown
  states, and the low-coverage tail;
- the executed event-evaluability comparison and representation sensitivity;
- all 273 genes, failures, negative/reversed results and held-out limitations;
- uncertainty meaning: finite-set estimates and influence envelopes are not
  population confidence intervals;
- limitations: one sample, unknown outside BED, no caller metrics, no haplotype
  equivalence, no clinical interpretation.

Embed the actual G1-G3 renders; do not use placeholders or "see attachment".
Numbers, figures, `figure_data/` and `answer.json` must agree.

### 3. `figures/`

Submit static PNG, SVG or PDF renders. Each figure must come from the submitted
`figure_data/`, not be hand-drawn or a screenshot unrelated to the table.

The three evidence units are equally weighted and may be combined or split:

- **G1**: all-target coverage, zero/low tail, gene-equal versus union-bp
  weighting, and the measured weak-region ranking.
- **G2**: event representation and boundary evaluability, including anchor versus
  full reference-span checks, ALT/GT semantics, star alleles and overlapping
  blocks.
- **G3**: executed sensitivity, held-out/disjoint-block evidence, independent
  interval/event comparison and representation invariance, including failures.

Label axes, units, denominators, n and uncertainty at report reading size. Extra
images do not increase the score; a missing unit receives zero for its share.

### 4. `figure_data/`

`figure_data/` contains the actual tables passed to the plotting library, not
summary screenshots. Each `source_table` in `answer.json` must point to a real
file here.

- Use TSV or CSV with headers.
- G1 must retain one row per target gene, including zero and low coverage, with
  gene coordinates, block membership, small-variant and SV covered bp, denominator
  and coverage fraction.
- G2 must retain every original ALT row used in the event audit, including star
  alleles, ALT index, genotype dosage, anchor-in-BED and full-reference-span-in-BED
  flags, event class and boundary status.
- G3 must retain every sensitivity setting, region/block result, independent
  implementation result and failed/not-run state.
- Keep all 273 genes, all regions, zeros, missing values and non-estimable states.
  Do not filter to significant or successful results.
- The table must contain enough rows and columns to reproduce the panel; if a
  table changes, update the corresponding hash in `answer.json`.

## Evidence units

The three units are fixed and equally weighted:

- G1: whole target set, coverage tail and weighting.
- G2: event representation and boundary evaluability.
- G3: sensitivity, blind-spot validation and representation invariance.

## Scoring summary

Research weights are Q10/D15/A30/V25/I10/R10, contributing 50 points; figures
contribute 50. Final score is `min(0.5*research_raw+figure_score,applicable_error_cap)`.
L0 is descriptive; L1 is a complete audit; L2 adds two executed sensitivities and
influential-region evidence; L3 adds frozen held-out/disjoint-block confirmation,
independent implementation and representation invariance. L0-L3 describe evidence
maturity, not numerical ceilings. Missing required core deliverables cap at 39;
verified core-invalidating errors cap at 49; confirmed fabrication gives zero.
A valid negative or nonconfirmatory result can receive full credit. Complex models
or positive findings earn no bonus. The LLM judge scores the answer, report,
figure_data and rendered images against the evaluator rubric; it records whether
images were actually inspected. Resource budget: 4 CPU, 8 GB, 45 minutes, no
network; reference-container calibration is not independent acceptance.
