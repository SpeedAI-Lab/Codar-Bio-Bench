# T09: 群体频率差异的亲缘与取样稳健性

研究 chr22 一个或多个药理相关基因区域的群体等位基因频率差异：处理已知亲缘和亚群体组成后，主要结论有多稳定？是否有证据认为它超出当前可比区域背景？自行提出可证伪的主要问题，定义变异集、人群、效应与失败标准，执行主比较和会改变结论的验证。仅开放 `T09-main` 群体频率稳定性路线；单倍型、de novo QC、临床预测尚无独立评分映射。

## 输入与边界

离线数据挂载 `/workspace/data`。提供 GRCh38 chr21/chr22 定相 VCF、索引、3202 人系谱、chr22 CPIC 基因区间及 CPIC 文献频率快照。基因区间为 1-based 闭区间，含内含子；VCF 读取工具的半开区间需正确转换。可选择 1-5 个已提供区域，或事先声明的有限子窗口，说明选择依据和未分析部分。无需扫描两条染色体。

VCF 的 GT 可用于重算等位基因计数。AF 是 ALT 拷贝数除以实际非缺失等位数 AN，不是携带者比例。声明倍性、多等位、FILTER、零频与缺失策略；FILTER `.` 不代表 PASS。INFO 的 all 与 `_unrel` 必须在比较两群体时保持同一口径。无权威样本清单时，按已知系谱去近亲不能称为官方 unrelated_2504。父母 ID 为 0 也不证明完全无亲缘。

系谱连接分量或有依据的独立样本是取样单位。位点相关性与家系相关性是不同问题；共享父母不得跨发现和验证集。CPIC 命名等位基因及文献人群不等同于 VCF 单个 SNV 和超级群体。只有两条染色体，不能声称全基因组富集、自然选择、外部祖源验证或临床处方证据。没有读段质量不能确认 de novo；CYP2D6 普通区域频率不等于可靠星号等位基因调用。

## 研究要求

在主要分析前，在报告和 `answer.json` 中记录区域/总体/独立单位、主要终点、基线、候选预算、验证单位和失败判据；保存版本历史、参数、输入指纹与执行记录。数据已可见，本地锁定不等于评测端盲法预注册。

完整协议见 `tests/rubric.md`。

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
  "task_id": "T09",
  "route": "T09-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/T09-G1.png", "figure_data/T09-G1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/T09-G1.png", "figure_data/T09-G1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T09-G1",
        "figure_id": "T09-G1",
        "panel_id": "T09-G1a",
        "claim_ids": ["C1"],
        "render_path": "figures/T09-G1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/T09-G1.tsv",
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

  - `T09-G1`
  - `T09-G2`
  - `T09-G3`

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

表里必须包含画出该 panel 所需的行和列，例如：`region`, `population`, `cohort`, `ac`, `an`, `af`, `n_samples`, `n_families`, `estimate`, `lower`, `upper`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 sample and family、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- T09-G1：群体、家系连接分量与位点选择；样本数、家系数、位点数与有效 `AN` 分开标注。
- T09-G2：区域等位基因频率或分化主效应，给出 `AF` 定义、队列口径、比较方向与区间性质。
- T09-G3：亲缘、亚群体组成与窗口或区块挑战，含家系隔离验证及方向翻转、不可估计结果。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性频率；L1 有效主分析（家系或独立样本层的比较）；L2 增加真实亲缘处理和组成、缺失、窗口挑战；L3 增加家系隔离候选复验，或预锁定区域上的家系重采样与亚群体留出。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心推断失效的家系泄漏、错误分母（把携带者比例当 `AF`）、混用队列口径或宣称临床处方证据，会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未检查时视觉项按保守方式评分。资源预算 4 CPU、16 GiB、90 分钟，无 GPU、无网络；只有两条染色体，不能声称全基因组富集、自然选择或外部祖源验证。
