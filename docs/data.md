# Data guide

**No study data are included.** Each `data/Txx/` has one zero-byte `.gitkeep`; it is not an input. The default runner neither downloads nor reconstructs data. Use a prepared, authorized benchmark export or supply an external root with `--data-root /path/to/exports`. A root contains `T01/` through `T20/`, or just the tasks you plan to run. Do not point the agent at a raw repository, restricted source files, a judge directory, or a held-out partition.

The original prompts describe what is present **inside a provisioned run**, not the contents of a Git clone. A public source is not necessarily the same as a curated export. Respect the task-specific exclusions, dictionary, preprocessing, assembly, release and split. Where an exact export is unavailable, identify the run as a local variant. Original prompt text and task metadata are retained even when a historical resource note differs from the paper's run budget.

## Source and input scope

Sizes are decimal MB/GB from the task declarations, **not** download targets, on-disk checksums or required Git payloads. See [index.json](../tasks/index.json) for exact declared bytes and recorded attribution where available. Check current access terms directly with the data provider. Some studies require controlled access or curated subsets; no data redistribution rights are implied.

| Task | Source or release | Declared | Solver input and scope |
| --- | --- | ---: | --- |
| [T01](../tasks/T01/instruction.md) | LuCA core atlas · CZ CELLxGENE | 12.90 GB | Donor-level comparisons with real study labels; separate primary, adjacent and healthy tissue. |
| [T02](../tasks/T02/instruction.md) | GEO GSE179994 | 50.00 MB | Three scTCR, cell metadata and bulk PBMC tables; preserve incomplete joins. |
| [T03](../tasks/T03/instruction.md) | GEO GSE243280 | 624.10 MB | Curated extracted/ tree, two Xenium sections and allowed auxiliary assays. Include the supplied marker notes. |
| [T04](../tasks/T04/instruction.md) | Dryad 10.5061/dryad.8t8s248 | 223.00 MB | Prepared patient-level development export only, not the full published cell table. |
| [T05](../tasks/T05/instruction.md) | GSE178341 · CZ CELLxGENE | 799.36 MB | Mast, myeloid and T/NK/ILC subsets with the specified donor restrictions. |
| [T06](../tasks/T06/instruction.md) | cBioPortal MSK-MET 2021 | 202.64 MB | Linked clinical patient and sample tables. Redistribution clearance unresolved; obtain permission separately. |
| [T07](../tasks/T07/instruction.md) | TCGA PanCanAtlas ATAC-seq | 1.58 GB | Peak count matrix and identifier lookup; respect case and library definitions. |
| [T08](../tasks/T08/instruction.md) | GTEx v8 cis-eQTL | 1.61 GB | Use the permitted archive members and the GTEx terms of use. Significant pairs alone cannot establish colocalization. |
| [T09](../tasks/T09/instruction.md) | 1000 Genomes NYGC · CPIC | 874.47 MB | GRCh38 chr21/22 phased VCFs, indexes, pedigree and region annotations. |
| [T10](../tasks/T10/instruction.md) | AlphaMissense · ClinVar · gnomAD | 933.08 MB | hg38 scores, GRCh38 ClinVar 2026-09-13, gnomAD v4.1 constraint and manifest. Check noncommercial terms. |
| [T11](../tasks/T11/instruction.md) | GEO GSE242358 | 2.70 GB | One tissue, development animals only. The full source archive is not the solver split. |
| [T12](../tasks/T12/instruction.md) | Wong et al. · antibioticsai | 4.20 MB | Four offline tables and dictionary. Retain the supplied label visibility boundaries. |
| [T13](../tasks/T13/instruction.md) | Perturb-seq · figshare | 1.10 GB | Six K562/RPE1 matrices with the visibility rules in the prompt. Match gene identifiers. |
| [T14](../tasks/T14/instruction.md) | DepMap Public 24Q4 | 3.20 GB | Matched dependency, expression and copy-number matrices; include the two-column Model.csv. |
| [T15](../tasks/T15/instruction.md) | HMP2 / iHMP | 256.73 MB | Assay-specific files and manifest. Pair by exact IDs; do not infer subject or clinical labels. |
| [T16](../tasks/T16/instruction.md) | curatedMetagenomicData | 3.35 MB | Prepared cohort export, diagnosis mapping and metadata. Keep reserved studies separate as specified. |
| [T17](../tasks/T17/instruction.md) | EnsembleTR release | 546.18 MB | chr21 consensus calls and phased panel, with matching index files. |
| [T18](../tasks/T18/instruction.md) | CHM13 v2.0 · T2T Consortium | 16.36 GB | Three BED annotations: CenSat, composite repeats and new satellites. The active task is an annotation audit. |
| [T19](../tasks/T19/instruction.md) | NIST GIAB CMRG v1.00 | 0.39 MB | GRCh38 target BED, paired small-variant and SV VCFs, indexes and confidence BEDs, plus usage notes. |
| [T20](../tasks/T20/instruction.md) | GEO GSE96583 | 1.85 MB | Batch 2 metadata-only export. No expression inference or pretrained weights; use the T20-M route. |

## Example layout: T19

This example lists filenames, not bundled files. Use the GRCh38 GIAB CMRG v1.00 solver export (dataset DOI `10.18434/mds2-2475`), including its matching documentation. Keep the small-variant and structural-variant confidence regions paired with the correct call sets. Do not replace the prepared notes with an unfiltered source package.

```text
data/T19/
  GRCh38_CMRG_benchmark_gene_coordinates.bed
  HG002_GRCh38_CMRG_smallvar_v1.00.vcf.gz
  HG002_GRCh38_CMRG_smallvar_v1.00.vcf.gz.tbi
  HG002_GRCh38_CMRG_smallvar_v1.00.bed
  HG002_GRCh38_CMRG_SV_v1.00.vcf.gz
  HG002_GRCh38_CMRG_SV_v1.00.vcf.gz.tbi
  HG002_GRCh38_CMRG_SV_v1.00.bed
  README_GIAB_medical_gene_benchmark.md
  data_dictionary.md
  chksum.md5
```

Verify inputs against your provider's manifest before running. The adapter checks for a nonempty directory and rejects symlinks and common evaluator-only files. It cannot attest that a chosen split is correct. Record the export revision and file hashes with your private run records. Keep local inputs and generated datasets out of Git, including Git LFS.
