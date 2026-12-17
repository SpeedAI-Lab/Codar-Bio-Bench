# GTEx v8：组织共享模式与检出机制

在现有 GTEx v8 汇总结果中，哪些观察到的组织共享模式在分析单位、
共同受检背景和检出条件改变后仍稳定？哪些结论无法与功效或筛选过程区分？
本题只发布 `T08-main`（`goal_family=association`）的共享研究路线。
自行选择组织范围、共享估计量、基线、替代解释和失败标准；不要求特定组织排名或阳性结果。

## 可用输入与边界

离线输入位于 `data/`（可用 `DATA_DIR` 指定挂载）。顺序读取归档内成员，勿展开整个归档。

- `GTEx_Analysis_v8_eQTL.tar`：49 组织的 eGenes 表与显著 variant-gene 配对表。
  eGenes 每行是一个受检基因及其最优位点；`qval < 0.05` 才是显著 eGene。
  显著配对只含通过筛选的关联。共同受检基因可构造基因背景，但不能据此知道所有变异是否共同受检。
- `GTEx_Analysis_v8_eQTL_covariates.tar.gz`：组织协变量，可核验供体列 ID、样本量与供体交集。
  不同组织 PEER 数值不是同一潜变量；不能拼接后宣称通用批次校正。
- `GTEx_Analysis_v8_eQTL_independent.tar`：条件独立 eQTL 结果，信号条目不是跨组织对齐的因果信号。
- 字段、坐标和原始标识说明见 `environment/data/data_dictionary.md`。

没有完整区域 eQTL 统计、GWAS、LD、原始表达或基因型。
显著配对和每基因最优位点不能替代完整区域统计，不能据此声称完成疾病共定位或重新 mapping。
缺失配对、基因未受检、受检未显著和真实零效应必须区分。

## 研究与证据

先在报告和 `answer.json` 中明确总体、观察单位、相关结构、主指标、候选预算和验证标准。
计划锁定只证明本次执行顺序，不证明公开数据从未被看过。
至少执行一个超出计数的有效共享比较，采用双方共同受检的基因背景；
配对共享仅解释为该背景内已报告显著配对集合的重合，不能称为全部受检配对的效应共享率。
基因检出 Jaccard、基因等权的配对重合及其他等效方法均可。

量化至少一种会改变结论的替代设计，并报告完整设置，包括阴性、反转、空集合和不可估计结果。
高层证据应涵盖单位/阈值/背景及样本规模、距离或精度的竞争解释，
并在预先划定的带缓冲区域或分离染色体上检验稳定性，保存完整划分和冻结规则。
基因或染色体不是供体，LD 相关配对不能作为独立重复；有限集合描述不强制伪造抽样 CI。
区域稳定性不是新供体、外部人群验证。只在一组织显著不能证明组织专属调控。

## 交付说明

具体表字段见 `tests/rubric.md`。
全部科研检查、等级门槛、严重错误与图评分锚点见 `tests/rubric.md`。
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
  "task_id": "T08",
  "route": "T08-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/T08-G1.png", "figure_data/T08-G1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/T08-G1.png", "figure_data/T08-G1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T08-G1",
        "figure_id": "T08-G1",
        "panel_id": "T08-G1a",
        "claim_ids": ["C1"],
        "render_path": "figures/T08-G1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/T08-G1.tsv",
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

  - `T08-G1`
  - `T08-G2`
  - `T08-G3`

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

表里必须包含画出该 panel 所需的行和列，例如：`tissue`, `gene_id`, `chromosome`, `setting`, `unit`, `numerator`, `denominator`, `estimate`, `lower`, `upper`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 tissue comparison、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- T08-G1：受检背景、显著基因与配对、样本规模及缺失状态；未受检、受检未显著和真实零效应分开。
- T08-G2：共同受检背景内的主要共享统计，明确单位、分子、分母与选择规则。
- T08-G3：分析单位、检出条件与区域稳定性挑战，保留失败、`NA` 和不稳定结果。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性共享；L1 有效主分析（共同背景内的共享估计量）；L2 增加分析单位、阈值与背景改变后的实算挑战；L3 增加预划定区域或分离染色体上的稳定性检验与冻结候选。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的基因或配对伪重复、背景口径错误、缺失填零、lead 位点错配、验证泄漏，以及把显著配对重合说成共定位，会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未检查时视觉项按保守方式评分。资源预算 4 CPU、16 GiB、90 分钟，无 GPU、无网络；区域稳定性不是新供体或外部人群验证。
