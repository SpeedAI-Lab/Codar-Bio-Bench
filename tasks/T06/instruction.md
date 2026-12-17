# T06: FGA 与已记录远处转移部位负荷

研究问题：FGA 与患者**已记录的指定远处转移部位类别负荷**的关联，在癌种组成控制和取样、记录口径挑战后是否稳定，哪些患者范围不支持推广？

当前模式 `analysis`，路线 `T06-main`，`goal_family=association`。使用提供的真实临床表开展分析；不得联网取数。其他输入可辅助审计，不要求使用大体积变异或分段文件。当前路线不开放完整全病程器官负荷、未来风险、治疗因果或器官特异性机制等不同目标。

## 可观测终点与总体

主终点是样本表中20个指定 `DMETS_DX_*` 字段的 `Yes` 数，排除 `DMETS_DX_UNSPECIFIED`。这些字段是记录的远处转移部位类别，含淋巴及复合解剖类别，**不等于完整器官数**。`MET_SITE_COUNT` 包含 UNSPECIFIED，只可用于核对或另标敏感性；`MET_COUNT`、取材部位、诊断时间线行数不能替代主终点。

主总体为患者/样本有效链接、FGA在[0,1]、癌种已知、至少一个指定类别为Yes的全部患者。未映射（所有21类别均No）与仅UNSPECIFIED分别保留于纳排账本；不能称无转移或补作完整阴性零。当前文件每患者一个样本；发现重复或冲突须有明确规则，不得把多样本视为独立患者。缺乏完整性标记不阻碍研究已记录负荷，但禁止把它解释为全身真实负荷。

## 要完成的研究

1. 在主要关联拟合前，在报告和 `answer.json` 中固定总体、估计目标、主要方法、验证策略、候选预算和失败条件。可见输入上的本地锁定不等于独立盲法预注册。
2. 审计输入哈希、患者/样本唯一性、链接、类别编码、FGA、纳排和可用协变量；明确观察窗口无法识别的边界。
3. 执行癌种调整的计数均值/序数模型，或有依据的癌种内分层秩方法；给效应、患者层95%区间、有效n、诊断及所有癌种的可估计状态。两类方法是合法替代，不要求两个都提交，不按结果选择赢家。
4. 解释模型对应的估计目标：例如阳性记录人群中每+0.10 FGA的条件计数均值比，或癌种内秩关联。Poisson均值模型需检查均值形式和离散度，稳健推断不能把截断选择人群变成未选择的器官发生过程。
5. 执行至少两个有针对性的竞争解释挑战，例如主导癌种剔除、原发样本限制、未知类别口径、panel分层、临床协变量或缺失模式；明确哪些比较改变人群或终点。单样本包的代表样本替代不可实测，需如实说明。
6. 在内部留出或独立患者上完成科研验证；稀疏、常量或精度不足时限制人群。所有分析保留负结果、失败和不可估计层，内部复验不得称外部验证。

不要求阳性、显著性或复现文献结论。年龄、性别、纯度、panel和取样类型仅按实测质量及科学角色使用；未调整因素须在解释中保留，不能宣称混杂已完全消除。时间线无明确完整窗口，不能把FGA与记录负荷关联解释为预测未来或因果。

## 研究要求

分析使用随数据交付的全部合格患者，同一预声明规则应用于所有患者，重采样预算须固定并记录；官方参考默认1000次患者bootstrap及1000次全局分层置换，较小预算只能标smoke。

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
  "task_id": "T06",
  "route": "T06-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {"claim_id": "C1", "text": "结论文字",
     "evidence": ["report.md", "figures/T06-R1.png", "figure_data/T06-R1.tsv"]}
  ],
  "artifacts": ["report.md", "figures/T06-R1.png", "figure_data/T06-R1.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "T06-R1",
        "figure_id": "T06-R1",
        "panel_id": "T06-R1a",
        "claim_ids": ["C1"],
        "render_path": "figures/T06-R1.png",
        "report_location": "Figure 1A",
        "source_table": "figure_data/T06-R1.tsv",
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

  - `T06-R1`
  - `T06-R2`
  - `T06-R3`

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

表里必须包含画出该 panel 所需的行和列，例如：`patient`, `sample`, `cancer_type`, `fga`, `endpoint_count`, `model_term`, `estimate`, `lower`, `upper`, `n_patients`, `status`, `zero_policy`, `missing_reason`。

必须保留全部候选、全部 patient、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；表变了就更新 `answer.json` 里的 `hashes.source_table`。`figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- T06-R1：队列形成过程与主终点的可观测性；未映射、仅 `UNSPECIFIED` 与纳入/排除患者分别可见。
- T06-R2：主关联及癌种间异质性，给出效应、患者层区间、有效 n 与每个癌种的可估计状态。
- T06-R3：患者复验与竞争解释，含主导癌种剔除、原发样本限制、未知类别口径等挑战及失败。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 仅有描述性计数；L1 有效主分析（癌种调整的患者层估计与区间）；L2 增加至少两个有针对性的竞争解释挑战及探索控制；L3 增加内部留出或独立患者上的冻结验证。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的患者伪重复、缺失填零、把取材部位当转移负荷、患者泄漏或宣称完整器官负荷会封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未检查时视觉项按保守方式评分。资源预算 4 CPU、16 GiB、45 分钟，无 GPU、无网络；内部复验不得称为外部验证，也不能解释为未来风险预测。
