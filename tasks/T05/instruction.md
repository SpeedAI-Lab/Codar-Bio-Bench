# T05: CRC immune expression, composition and within-subtype state

Design and execute a falsifiable study of tumor-associated expression in a sufficiently supported immune lineage. Determine how much of the observed difference is compatible with subtype composition and how much persists within subtypes or after subtype standardization. Define your estimand, expression layer, independent unit, candidate discovery and validation strategy. Challenge the result with actual processing/coverage sensitivity and held-out paired donors. Institution-balanced sampling within this study does not establish cross-institution replication.

Only the recommended expression/composition question is active (`T05-main`, `association`). CD8, myeloid or another supported lineage may be chosen; no particular gene direction, exhaustion narrative, model brand or significant finding is required. Pure abundance, cross-lineage correlation and spatial questions need separate future contracts.

## Available inputs and boundaries

The offline mount is `/workspace/environment/data` (override with `DATA_DIR`). The evaluator source contains 122,913 cells, 62 donors and 38,361 genes in three H5AD files; only the prepared development subset is visible: `cellxgene_t_nk_ilc_cells.h5ad`, `cellxgene_myeloid_cells.h5ad`, `cellxgene_mast_cells.h5ad`. They contain immune subsets, not complete tumor, epithelial or stromal populations.

`X` is normalized log1p expression. `raw.X` is a stored count layer; audit its provenance, nonnegative integer values and `raw.var` gene IDs before count analysis. Integer storage alone does not establish provenance. ENSG identifiers are authoritative; symbols in `feature_name` require unique mapping. A donor mean of X supports expression trends, but summed/rounded X is not UMI count data.

Build the hierarchy using `donor_id`, `PatientTypeID`, `biosample_id`, `ProcessingMethod` and `TissueSource`. Donors, not cells or libraries, are independent biological units. Only strict `_T` and `_N` suffixes mean tumor and normal. Keep `_TA`, `_TB` and every other suffix as `other`; do not infer metastasis or extra paired tumors. Processing includes unsorted, Live, CD45+ and mixUnsortCD45. Do not silently combine incompatible sampling processes. Report actual lineage/subtype support after filtering; file-wide pair counts cannot replace it. Do not infer undocumented technical-library relationships from ID spelling.

`Site` and `Grade` may be donor-constant and collinear with donor fixed effects. Audit design rank and common support. `X_tsne` is an expression embedding, not physical coordinates. These inputs cannot establish spatial hubs, contact, recruitment, functional inhibition or causal mechanisms.

## 研究要求

Record the analysis plan in the report and `answer.json` before the primary analysis: question, population, endpoint/scale, donor and validation units, comparator, candidate budget, discovery/validation split, processing and coverage rules, failure criterion and plan version. Record amendments and freezes; a local hash records identity but is not external preregistration.

Gene selection and learned program weights must use discovery donors only. A within-donor bootstrap after full-data selection is robustness, not independent validation.

## 交付物

只提交四项，不需要 `plan.json`、`run.sh`、原合同中的固定 TSV、独立代码目录，也不需要单独的 `figure_manifest.json`；panel 清单并入 `answer.json` 的 `figures.panels[]`。

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读的结论、冻结声明、证据路径和每个 panel 的身世 |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证，三选一 |
| `figures/` | 成品静态图 |
| `figure_data/` | 画图实际使用的数据表，并承载原审计表的全部列 |

所有路径相对提交根目录，不允许绝对路径、`..` 或符号链接；`artifacts` 列文件而不是目录。表用 UTF-8 TSV 或 CSV 并带表头；数值必须是严格有限值，**空单元格表示不可估计，绝不是 0**；计数为非负整数，概率用 0..1 分数；表可加列。

### 1. `answer.json`

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T05",
  "route": "T05-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/E1.png", "figure_data/E1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/E1.png", "figure_data/E1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "E1",
        "figure_id": "E1",
        "panel_id": "E1a",
        "claim_ids": ["C1"],
        "render_path": "figures/E1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/E1.tsv",
        "row_selector": {"included": 1},
        "transforms": [{"type": "none"}],
        "uncertainty": {"kind": "interval", "method": "declared", "unit": "declared", "scope": "declared"},
        "axes": {"x": "x", "y": "y"},
        "denominator": "explicit denominator",
        "n": 12,
        "zero_policy": "retain not_detected",
        "missing_policy": "blank with reason",
        "clipping": "none",
        "hashes": {"source_table": "<64 hex>", "render": "<64 hex>"}
      }
    ]
  }
}
```

字段规则：

- `summary`：一段话覆盖研究问题、主结果和边界；不能写“见报告”。
- `claims`：`claim_id` 唯一，`text` 非空，`evidence` 必须是真实存在的相对路径，至少覆盖报告、对应图和底表。
- `limitations`：写明不能推什么；独立单位、内部验证与外部验证的界限必须说清。
- `figures.report_path`：`report.md`、`report.html`、`report.pdf` 三选一。
- `figures.panels[]`：每个 panel 一条。
  - `unit_id`：必须是下列证据单元之一，三个单元必须全部覆盖：

  - `E1`
  - `E2`
  - `E3`

  - `figure_id` + `panel_id`：提交内唯一。
  - `claim_ids`：必须引用顶层 `claims` 中存在的 `claim_id`。
  - `render_path`：`figures/` 下真实存在的静态图。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector` / `transforms` / `axes`：画了什么、怎么变换。
  - `uncertainty`：区间类型、方法、单位、范围；不得把非独立单位标成独立重复。
  - `denominator`：明确定义的分母。
  - `n`：独立单位数（按本题声明的独立单位，不是细胞数、行数或抽样次数）。
  - `zero_policy` / `missing_policy` / `clipping`：零值、缺失和裁剪的处理。
  - `hashes`：`source_table` 和 `render` 的 64 位小写 SHA256。

### 2. 报告

`report.md`、`report.html` 或 `report.pdf`，三选一。必须覆盖上述三个证据单元，并给出研究设计、数据审计、方法、全部候选与失败结果、局限。

### 3. `figures/`

静态渲染图（PNG、SVG 或 PDF），单元等权，可合并 panel，不接受只有交互图。必须从 `figure_data/` 实际渲染，不能手绘或截图拼贴。

### 4. `figure_data/`

TSV 或 CSV，文件名自由，路径相对提交根目录。`answer.json` 中每个 panel 的 `source_table` 必须指向这里的真实文件。

表里必须包含画出该 panel 所需的行和列，例如：`cell_type`, `subtype`, `donor`, `biosample`, `processing`, `institution`, `denominator_kind`, `numerator`, `denominator`, `estimate`, `lower`, `upper`, `n_donors`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 donor、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- E1：供体配对与生物样本、处理方式、机构覆盖；被排除样本及理由、other 与低/零支持单列。
- E2：总体谱系效应与亚型内或组成标准化后的效应并列；明确表达尺度与分母，细胞数不能当作供体重复。
- E3：冻结候选在留出供体或机构上的结果、组成与处理敏感性，含相反、失败和不可估计状态。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性清单；L1 有效主分析（供体层估计、分母与不确定性）；L2 增加实算的组成、处理与覆盖敏感性及探索控制；L3 增加冻结候选后的供体或机构留出确认与供体层不确定性。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的细胞伪重复、供体泄漏、把归一化 `X` 当计数、处理方式混杂或组织标签错分会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未实际检查时 figure review 为 `needs_review`。资源预算 4 CPU、32 GiB、120 分钟，无 GPU、无网络；机构平衡的同研究留出不等于跨机构或外部临床验证。
