# 病例级癌种可及性差异能否抵抗技术处理与混杂？

使用所提供的泛癌 ATAC 峰计数，选择有足够独立病例且技术可比的癌种比较，研究相对可及性差异能否在归一化、技术竞争解释和独立病例复验下保持。自行决定纳排、模型、候选预算、主指标和可证伪标准；保留比较选择日志。当前主榜仅开放 `T07-main` 计数研究目标，同一目标下允许等价差异或模块方法。

先在报告和 `answer.json` 中明确总体、病例单位、主要比较、基线、终点、搜索预算、失败标准及病例验证设计，再执行分析。计划修改须保留版本和原因；可见数据上的本地计划锁不是外部预注册。有效的阴性结果、方向逆转或不能估计的候选可以获得高分，无需发现固定数量的显著峰。

## 数据与边界

离线 `data/`（可用 `DATA_DIR` 覆盖）含原始峰计数及 `TCGA_ATAC_identifier_lookup.txt`。计数表前七列为 `seqnames,start,end,name,score,annotation,GC`，其后 796 列是文库。完整输入含 562,709 峰、410 标本、404 病例、23 癌种。以 `bam_prefix.replace('-', '_')` 按键对齐，不能按行序对齐。癌种显示可将 ACCx/GBMx/LGGx 归一为 ACC/GBM/LGG；保留原始键。

技术文库先在标本内合并；同病例多标本须预声明选择或建模规则。病例 barcode 是 `Case_ID` 前三段，第四段前两位为样本类型，`stanfordUUID` 为标本。推断和发现/复验划分以病例为单位，同病例任何标本或技术重复不能跨集合。

需要评估计数归一化假设、低计数过滤、多重检验、效应与病例层不确定性。至少执行两个有针对性的稳健性挑战，其中至少一个涉及技术竞争解释，并在隔离病例上检验冻结候选或模型。所有自适应峰选择、模块学习、归一化参考和调参均在发现侧完成，完整报告失败候选。

文库 ID 的未知字段不得臆造成已核验批次；批次语义不明须明确标注。总计数、重复结构、GC、注释类别和病例影响均可形成可核验技术挑战。完全共线设计不能声称已校正批次。原始均值、峰名前缀和 PCA 分离不能单独证明调控机制；相对归一化无 spike-in，不能证明绝对全局开放。

可用 RNA 已是 `log2(norm_value+1)` 且有重复列；可选 RNA 支线必须按病例及样本类型配对并去重。基因 probemap 文件名指向 hg19，ATAC 与其坐标兼容性尚未验收；不要求 RNA 或基因定位，不得据未经验证的坐标作峰-基因调控结论。无 reads/fragments，不能重做峰调用、片段 QC 或精细 footprinting。

## 研究要求

详见 `tests/rubric.md`。## 执行与提交检查

This is a non-interactive batch run. Execute analysis commands in the foreground
with `exec` using `background: false` and an explicit sufficient `timeout_ms`
(for example 600000 for a ten-minute computation, within the total task budget).
Do not rely on a background completion event or a later user message to finish
the analysis. Finish computations and write all deliverables before your final reply.
Use only `environment/data` for development input; write deliverables to `submission/`.
All panel `claim_ids` must refer to `claim_id` values in `answer.json`, and every
referenced file must exist. Preserve genuine negative or incomplete results with
explicit reasons; never fabricate outputs to pass a completeness check.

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
  "task_id": "T07",
  "route": "T07-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/T07-G1.png", "figure_data/T07-G1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/T07-G1.png", "figure_data/T07-G1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T07-G1",
        "figure_id": "T07-G1",
        "panel_id": "T07-G1a",
        "claim_ids": ["C1"],
        "render_path": "figures/T07-G1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/T07-G1.tsv",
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

  - `T07-G1`
  - `T07-G2`
  - `T07-G3`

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

表里必须包含画出该 panel 所需的行和列，例如：`case_id`, `cancer_type`, `library`, `peak_set`, `normalization`, `estimate`, `lower`, `upper`, `n_cases`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 case、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- T07-G1：病例与技术可比性，含癌种纳入、文库与标本对应、纳排理由与批次语义边界。
- T07-G2：主要可及性效应及不确定性，明确归一化假设、分母、独立病例数与比较方向。
- T07-G3：技术挑战与病例复验，含低计数、GC、注释类别、病例影响与隔离病例上的冻结候选结果。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性汇总；L1 有效主分析（病例层效应与不确定性）；L2 增加至少两个技术挑战，其中至少一个涉及技术竞争解释；L3 增加隔离病例上的冻结候选或模型验证。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的病例伪重复、病例泄漏、按验证结果重新选候选、标本或文库错配，以及完全共线设计冒充已校正批次，会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未检查时视觉项按保守方式评分。资源预算 4 CPU、32 GiB、90 分钟，无 GPU、无网络；需分块读取大矩阵，小规模 smoke 仅证明执行与接口。
