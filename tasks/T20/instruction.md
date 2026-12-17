# 配对供体的回收细胞组成研究

Release v0.6.0 ships the complete dataset in a single partition.
Scientific validation is required and assessed under V1/V2/V3; L0-L3 are descriptive,
not numerical ceilings. Source-package totals below are context; recompute every denominator from
the shipped data and never infer records from those totals.

研究 batch2 刺激实验中，哪些条件相关细胞组成变化在供体配对与质量过滤变化后仍稳定。提出可证伪的主要问题，自选合理效应、基线与验证方法，并解释反例与不确定性。

当前仅开放 `T20-M` 元数据路线，`mode=analysis`、`goal_family=association`。batch2 的 8 名狼疮患者分别有 ctrl/stim 条件；ctrl 不是健康人对照。供体对是独立推断单位，细胞数是组成分母。batch1 的 A/B/C 是混样池，与 batch2 供体不重合，不能跨文件配对或把样本池当刺激条件。

离线输入位于 `/workspace/data`，字段见该目录的 `data_dictionary.md`。隔离导出仅含 batch2 的细胞标识、细胞类型、质量、供体与条件标签；原全集派生的 tSNE 坐标与 cluster 不导出。既有 cell type 注释的上游历史仍须承认。现有数据可研究回收细胞相对组成，不能完成 scGPT 推理、分子响应或体内绝对丰度研究。T20-F 模型评价及池效应/投影结构替代路线尚未开放。

执行供体内 stim−ctrl 百分点差，并以全部配对供体等权均值为主汇总；交付完整预声明类型族的效应、供体层 t 区间、有效配对数、同方向数和逐供体证据。t 区间依赖独立供体和近似正态差值，配对供体数有限时难以检验此假设。审计 all、singlet、typed-singlet，分别保留 doublet、ambs、未知类型与缺失供体；零分母必须不可估计。至少挑战两类过滤、组成参照或深度因素。细胞重采样不能充当供体 CI。配对零模型枚举全部供体符号配置，解释对称性/交换性，禁止 p<0.05 门槛。

无显著类型、反向结果、过滤敏感或不可估计结果均可获得完整分数。评价方法和证据，不奖励某种算法或阳性方向。置信区间的推断单位是供体；如报告对数比，注明参照、零处理与尺度。

## 交付物

只提交以下四项；不评价额外文件：

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读结论、图表索引和 scientific validation |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证 |
| `figures/` | M1-M3 静态图 |
| `figure_data/` | 画图实际使用的面板数据 |

所有路径相对提交根目录；不允许绝对路径、`..` 或符号链接。`artifacts` 列文件，不列目录。

### 1. `answer.json`

`answer.json` 是唯一的机器可读答案；panel 清单在 `figures.panels`，`scientific_validation` 也放在同一个文件里。

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T20",
  "route": "T20-M",
  "mode": "analysis",
  "summary": "一段话回答问题",
  "claims": [
    {
      "claim_id": "C1",
      "text": "结论文字",
      "evidence": ["report.md", "figures/M2.png", "figure_data/M2_donor.tsv"]
    }
  ],
  "artifacts": ["report.md", "figures/M2.png", "figure_data/M2_donor.tsv"],
  "limitations": ["不能下什么结论"],
  "figures": {
    "report_path": "report.md",
    "panels": [
      {
        "unit_id": "M2",
        "figure_id": "M2",
        "panel_id": "M2a",
        "claim_ids": ["C1"],
        "render_path": "figures/M2.png",
        "report_location": "Figure 2A",
        "source_table": "figure_data/M2_donor.tsv",
        "row_selector": {"filter": "typed-singlet"},
        "transforms": [{"type": "percentage_points"}],
        "uncertainty": {"kind": "95% CI", "method": "donor t", "unit": "donor", "scope": "paired donors"},
        "axes": {"x": "effect_pp", "y": "cell_type"},
        "denominator": "donor-condition total cells",
        "n": 8,
        "zero_policy": "retain observed zero counts; zero denominator is not estimable",
        "missing_policy": "retain __missing__ with reason",
        "clipping": "none",
        "hashes": {
          "source_table": "<64 位小写 SHA256>",
          "render": "<64 位小写 SHA256>"
        }
      }
    ]
  },
  "scientific_validation": {
    "status": "supported",
    "endpoint": "报告声明的同一条主终点",
    "estimate": 1.2,
    "uncertainty": "供体层 95% t 区间；细胞重采样不能代替",
    "baseline": "同一供体的 ctrl 组成",
    "limitations": "8 名患者的小样本；不能推断绝对丰度、分子响应或模型性能"
  }
}
```

字段要求：

- `summary` 直接回答问题，不要只写“见报告”。
- `claims[]` 每条有唯一 `claim_id`、`text` 和真实存在的相对 `evidence` 路径；正向结论至少覆盖报告、对应图和底表。
- `artifacts` 列报告、图和 `figure_data/` 的实际文件。
- `limitations` 说明不能推断什么：不能把回收比例当绝对丰度，不能把批次/池效应当刺激效应，不能把 tSNE 当模型响应，不能做 scGPT 推理。
- `figures.report_path` 是实际提交的报告。
- `figures.panels[]` 是合并后的 figure manifest，每个 panel 记录：
  - `unit_id`：只能是 `M1`、`M2`、`M3`。
  - `figure_id` + `panel_id`：在当前单元内唯一。
  - `claim_ids`：引用顶层 claims。
  - `render_path`：`figures/` 下的真实静态图。
  - `report_location`：报告中的图号或章节。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector` / `transforms`：用了哪些行、做了什么变换。
  - `uncertainty`：区间类型、方法、单位、范围；供体层 t 区间必须注明。
  - `axes`、`denominator`、`n`、`zero_policy`、`missing_policy`、`clipping`。
  - `hashes`：`source_table` 和 `render` 的小写 SHA256；因为不交代码，不需要 code hash。
- `scientific_validation` 必须在同一个 `answer.json` 内，不是单独文件：
  - `status`：`supported`、`negative`、`uncertain`、`not_estimable` 或 `refuted`。
  - `endpoint`：与报告声明的主终点完全一致。
  - `estimate`：有限数值或明确的不可估计字符串。
  - `uncertainty`、`baseline`、`limitations`：非空。
- 无法解析、缺 `answer.json` 或缺 `scientific_validation` 按缺失核心产物处理。

### 2. 报告：`report.md` / `report.html` / `report.pdf`

报告必须包含：

- 可证伪问题、总体、独立单位、主效应、分母和最小有意义效应；
- batch1 池与 batch2 供体的区别，ctrl 不是健康对照，不能跨文件配对；
- all/singlet/typed-singlet 的审计，`doublet`、`ambs`、未知类型和缺失供体的处理；
- 每个供体的 ctrl/stim 计数、denominator、proportion 和配对差；
- 全部主类型的效应、供体层 t 区间、有效配对数、同方向数、多重性；
- 两类以上过滤/组成/深度敏感性；
- 全部供体符号配置的配对零模型、对称性假设和 discordant/failed donors；
- 阴性、反向、过滤敏感、不可估计和未执行状态；
- 局限：小样本、技术混杂、不能推断绝对丰度/分子响应/模型性能。

报告必须真实嵌入 M1-M3，不能放占位符。报告、`figure_data/`、`figures/` 和 `answer.json` 必须一致。

### 3. `figures/`

M1-M3 等权，可拆 panel 或合并：

- **M1**：供体-条件配对支持、质量/缺失分类、各过滤分母。
- **M2**：全部主类型的逐供体效应、供体等权汇总、区间和 n。
- **M3**：两类实际敏感性挑战、供体级验证、配对零模型、discordant/failed donors。

图为静态 PNG/SVG/PDF，必须从 `figure_data/` 实际渲染；不能用手绘示意图、截图拼贴或 tSNE 投影代替组成效应。标签、单位（百分点/比例/log 比）、分母、n 和区间要在报告阅读尺寸下可读。

### 4. `figure_data/`

`figure_data/` 保存每个 panel 实际传给绘图库的数据，不是报告截图。每个 `source_table` 必须指向真实文件。

- M1：完整 donor × condition × cell_type × filter 网格，包含 count、denominator、proportion；保留零计数和 `__missing__`。
- M2：每个合格 donor/type 的 ctrl、stim、effect、unit；另有汇总表包含全部主类型的 effect、lower、upper、p/q、n_pairs 和状态。
- M3：敏感性设置、donor validation、配对 null 的每个符号配置、discordant/failed donor 结果。
- 保留全部主类型、全部 donor、零分母、不可估计和未执行状态；不能只留显著或成功结果。
- 表变化时更新 `answer.json` 中对应 `hashes.source_table`。

## 评分摘要

Q10/D15/A30/V25/I10/R10，科研 50 分、图表 50 分；总分为
`min(0.5*research_raw+figure_score,applicable_error_cap)`。L0 为描述性；L1
要求有效供体配对、效应、区间、多重性和逐供体证据；L2 增加两类实算敏感性；
L3 增加冻结供体级复核、全部符号配置的配对零模型和 failed/discordant donor
分析。L0-L3 只描述证据成熟度，不设数字层级封顶。缺核心产物封顶 39；核实核心
错误封顶 49；确认核心伪造为 0。有效阴性、反向或不可估计结果可获完整科研分。
LLM judge 按评测器 rubric 读取 answer、报告、figure_data 和实际图像，并记录是否
检查了图像。资源为 2 CPU、8 GB、45 分钟，无 GPU、无网络；可用
numpy/pandas/scipy/matplotlib，无需下载模型。
