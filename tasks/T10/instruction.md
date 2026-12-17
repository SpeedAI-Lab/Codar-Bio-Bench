# AlphaMissense: reliability across genes and clinical evidence quality

Study whether AlphaMissense's clinical-label discrimination is stable across genes
and review quality, and whether an interpretable alternative rule or population
constraint information gives reproducible improvement. Choose and justify a primary
question, eligible population, score/transcript handling, endpoint, baseline,
validation design and falsification criterion. Pure evaluation with frozen rules
and learning with properly isolated fitting are equally eligible. Only route
`T10-main` (`goal_family=prediction`) is currently scored.

Inputs in `/workspace/data` are the hg38 AlphaMissense variant and transcript-mean
tables, GRCh38 ClinVar 2026-09-13 VCF plus index, and gnomAD v4.1 transcript
constraint table. See `data/data_dictionary.md` and `data/manifest.json`.
Use `DATA_DIR` or `DATA_PATH` for an alternative offline mount. Do not download data.
No patient phenotypes, functional truth, historical variant classification dates,
original model training membership, or model weights are supplied.

The public baseline uses maximum continuous AM score per CHROM/POS/REF/ALT,
and exact ClinVar labels: positive `Pathogenic`, `Likely_pathogenic`,
`Pathogenic/Likely_pathogenic`; negative `Benign`, `Likely_benign`,
`Benign/Likely_benign`. Other labels are unlabelled, never automatic negatives.
Only distinct A/C/G/T single-base substitutions enter this baseline. Keep AM
ambiguous records when they have eligible clinical truth. Coordinates are 1-based
GRCh38. Audit matching, duplicates, excluded/missing cases, review strings,
transcript mapping, and changes in class and gene coverage.

You may justify additional label/transcript sensitivities, but retain the baseline
comparison. The required endpoint uses the fixed exact-label whitelist;
alternative views must not change the submitted prediction population.
Use reliable ENST-to-gene mapping; deleting an NM_ version does not produce ENST.
One variant has one outcome. Keep linked genes in a single validation component
when variants span genes, or explicitly exclude ambiguous variants and assess that
choice. All fitting, preprocessing, calibration, threshold and rule selection must
be confined to training/inner validation. Declare input availability and candidate
budget before analysis; retain any plan amendments and their timing.

Quantify at least one factor that can make global performance misleading, and
execute validation appropriate to the claim. Report continuous AM baseline,
prevalence, coverage, micro and gene-balanced views, uncertainty respecting gene
dependence, and every planned sensitivity including failures. Single-class groups
have unavailable AUROC, not an invented 0.5. Learning methods also need a simple
prior baseline. Paired improvement comparisons must use the same variants.

Deliver `answer.json`, a report, `figures/` and `figure_data/`. Include rendered
figures, bottom tables and reproducible panel metadata. Equivalent visual forms
are welcome; disclose denominators, uncertainty, failure and unestimable groups.

Scoring is 50 research points plus 50 figure points. Public criteria and tiers are
in `tests/rubric.md`. No performance or positive-gain threshold is
required: well-supported negative results can receive full credit. Internal
ClinVar evaluation does not establish clinical risk, prospective transfer, or
independence from the original AM training/selection exposure. LoF constraint is
not missense truth or cellular essentiality. Verified core leakage, false clinical
truth or destructive mapping errors cap the score at 49; confirmed fabrication
scores zero. Independent review is required for a scientific grade.

Budget: 4 CPU, 16 GB RAM, 60 minutes, no GPU or network. Stream the roughly 5.49 GB
uncompressed AM table once, then reuse compact matched data. Bounded smoke runs
must explicitly label their population and cannot stand in for full validation.

## Required evaluator-side scientific validation

The evaluator withholds 10% of whole connected gene components before development.
Only curated development data are available for fitting or discovery; raw full-cohort
files above describe the evaluator source and must not be mounted to the solver.
Preserve representation choice: mapping rows include original AM classes and protein
annotations; scoped transcript means and gnomAD fields allow predeclared transcript,
canonical/MANE and constraint audits. Do not use AM classes as clinical truth.
Private clinical labels and review strata never enter the prediction inputs.
Predeclare the candidate representation, preprocessing and all fitting before the
primary analysis. The required primary endpoint is `paired candidate-minus-max-AM AUROC`, with AP,
component-balanced AUROC, review strata and single-class support as sensitivities.
The evaluator computes paired component-bootstrap uncertainty and paired
differences from actual predictions, not from a fixed baseline alone.
The reference minimum meaningful gain is 0.01 absolute AUROC; zero/negative gains,
wide intervals and unestimable groups are legitimate scientific results.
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
  "task_id": "T10",
  "route": "T10-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/T10-G1.png", "figure_data/T10-G1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/T10-G1.png", "figure_data/T10-G1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T10-G1",
        "figure_id": "T10-G1",
        "panel_id": "T10-G1a",
        "claim_ids": ["C1"],
        "render_path": "figures/T10-G1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/T10-G1.tsv",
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

  - `T10-G1`
  - `T10-G2`
  - `T10-G3`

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

表里必须包含画出该 panel 所需的行和列，例如：`gene`, `variant`, `truth_class`, `prediction`, `auroc`, `lower`, `upper`, `n_variants`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 gene、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- T10-G1：真值、临床标签分层、四键匹配与基因选择，单类组和不可估计状态可见。
- T10-G2：主要与分组可靠性，给出配对 `candidate-minus-max-AM AUROC`、区间、分层结果与有效变异数。
- T10-G3：基因隔离验证与竞争解释，含转录本/约束映射、患病率与组成挑战及失败状态。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性分布；L1 有效主分析（配对差异与不确定性）；L2 增加评审质量、转录本与患病率/组成挑战；L3 增加基因隔离验证与配对增益。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的基因泄漏、按测试集挑方法、把 AM 类别当临床真值或四键映射错误，会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未检查时视觉项按保守方式评分。资源预算 4 CPU、16 GiB、60 分钟，无 GPU、无网络；单类组没有 AUROC，不能填 0.5 冒充。
