# 跨患者可复核的 CODEX 局部环境与 T 细胞表型关联

利用提供的细胞表，研究局部细胞环境是否与一种 T 细胞检查点或增殖表型相关，
并区分局部环境、细胞亚型组成以及患者与核心异质性。声明可证伪的主要问题，
自行选择有支持的环境表示、分析方法、支持门槛及竞争解释，在未参与候选选择的
患者中检验主要结论。允许弱关联、方向相反、不可估计和验证失败。

## 数据边界

离线输入为 `/workspace/data/CRC_clusters_neighborhoods_markers.csv`。原始总体有 258,385 行、
35 位患者、140 个 spots/TMA 核心、70 个 Region；正式开发只挂载 31 位完整患者，
另外 4 位完整患者由评测器私有保存。开发输入实际行数和支持必须重新审计。独立推断和划分单位为患者；
同患者四个核心不是四个独立病例。每个 Region 含两个核心，空间计算必须按 spot 隔离。
`X:X`、`Y:Y` 是质心像素坐标，不是微米；质心邻接不是实测膜接触。
29 个 `ClusterName` 标签包含 dirt，9 个命名邻域之外有 4,566 个未命名细胞。
58 个强度通道包含核染色；15 个二值共表达门控不能与连续强度混称。
无原始图像、组织掩膜、接触矩阵、生存时间或事件。`groups` 语义未经核实，
不得将其猜测为 CLR/DII 或临床分组。已有邻域为上游全材料注释，不能宣称为自己
训练且完全未接触留出患者的模型。

`environment/data/data_dictionary.md` 的字段描述可用于定位输入，但其中旧 Q1-Q4
固定保留 dirt、固定分母和不重加权规则已被本题的交付合同取代。自行声明合理排除，
必须审计 dirt、未命名邻域、缺失和低分母；不得修改原始输入。

## 研究要求

- 在报告和 `answer.json` 中声明主要比较、总体、患者单位、表型和环境定义、基线、
  效应尺度、候选预算、支持门槛、患者划分、冻结点以及失败标准；不再需要单独的
  `plan.json`。记录变更；本地哈希不能证明盲法。
- 环境可用既有注释、核心内 kNN/半径组成或其他可追踪表示。重建图应排除中心细胞，
  不得跨核心连边；不能用目标表型定义环境再验证同一表型。
- 至少两个有支持的亚型，或明确的亚型内与混合总体对照。为每个亚型声明门控列、
  阳性数和分母。不得把全邻域比例当作亚型内表型概率。
- 执行患者/core 层有效主分析，报告效应、患者级不确定性、完整候选和不可估计状态。
  选择门槛要有依据；不得通过只保留显著项制造稳定结果。
- 实算空间尺度或支持阈值变化、质量/dirt 与批次影响，以及空间负对照或核心/患者
  影响分析。最高证据层还要求冻结候选和参数后的患者整体留出/嵌套验证。
- 解释组成、局部关联与患者异质性，说明门控与类型注释的残余循环风险。关联不能
  单独证明因果、耗竭、真实接触或预后。验证推翻初始假设不扣结果方向分。

## 交付物

只提交四项，不需要 `plan.json`、`run.sh`、六张固定 TSV、独立代码目录，也不需要
单独的 `figure_manifest.json`；panel 清单并入 `answer.json` 的 `figures.panels[]`。

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读的结论、冻结声明、证据路径和每个 panel 的身世 |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证，三选一 |
| `figures/` | 成品静态图 |
| `figure_data/` | 画图实际使用的数据表，并承载原审计表的全部列 |

所有路径相对提交根目录，不允许绝对路径、`..` 或符号链接；`artifacts` 列文件而不是目录。
表用 UTF-8 TSV 或 CSV 并带表头；数值必须是严格有限值，**空单元格表示不可估计，绝不是 0**；
计数为非负整数，概率与概率差用 0..1 分数；表可加列。

### 1. `answer.json`

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T04",
  "route": "T04-main",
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
        "row_selector": {"spot": "A1", "included": 1},
        "transforms": [{"type": "none"}],
        "uncertainty": {"kind": "finite-population census", "method": "none", "unit": "core", "scope": "one spot"},
        "axes": {"x": "x_pixel", "y": "y_pixel"},
        "denominator": "subtype_cells_in_core",
        "n": 4,
        "zero_policy": "retain not_detected",
        "missing_policy": "blank with reason in figure_data",
        "clipping": "global extent shown; local crops annotated",
        "hashes": {"source_table": "<64 位 SHA256>", "render": "<64 位 SHA256>"}
      }
    ]
  }
}
```

字段规则：

- `summary`：一段话覆盖研究问题、主结果和边界；不能写“见报告”。
- `claims`：`claim_id` 唯一，`text` 非空，`evidence` 必须是真实存在的相对路径，至少覆盖报告、对应图和底表。
- `limitations`：说明关联不能证明因果、耗竭、真实膜接触或预后；患者留出不是外部临床验证。
- `figures.report_path`：`report.md`、`report.html`、`report.pdf` 三选一。
- `figures.panels[]`：每个 panel 一条。
  - `unit_id`：`E1`、`E2`、`E3`，三个单元必须全部覆盖。
  - `figure_id` + `panel_id`：提交内唯一。
  - `claim_ids`：必须引用顶层 `claims` 中存在的 `claim_id`。
  - `render_path`：`figures/` 下真实存在的静态图。
  - `report_location`：如 `Figure 1A`、`Results §3`。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector` / `transforms` / `axes`：画了什么、怎么变换；像素坐标必须等比例。
  - `uncertainty`：区间类型、方法、单位、范围。E1 的有限总体计数不需要人造误差棒；E2/E3 必须是**患者层**区间，不能写成细胞层精度。
  - `denominator`：明确定义的分母（该亚型的细胞数，不是全部细胞）。
  - `n`：独立单位数（**患者数**，不是细胞数、不是核心数）。
  - `zero_policy` / `missing_policy` / `clipping`：零分母、缺失值、裁剪与局部放大的处理。
  - `hashes`：`source_table` 和 `render` 的 64 位小写 SHA256。

### 2. 报告

`report.md`、`report.html` 或 `report.pdf`，三选一。必须包含三个等权图证据单元，并给出：

- 主要比较与估计对象；`contrast` 的两个有序环境标签（前者减后者）；
- `subtype_map`：`ClusterName` → 门控列的精确映射；`UNNAMED` 用于缺失标签；
- `environment_definition`：kind 与参数；使用既有邻域时 kind 为 `provided_neighborhood`；
- `support_threshold`、`method`、`seed`、纳入的患者 ID；
- 核心纳入/排除审计，包括 dirt、未命名、低分母与被排除的核心；
- 尺度/支持阈值、质量/dirt、批次的实算敏感性；
- 空间负对照或核心/患者影响分析；
- 冻结候选与环境定义后，在留出患者上的结果与失败；
- 局限：质心不等于膜接触，关联不等于因果或预后。

### 3. `figures/`

静态渲染图（PNG、SVG 或 PDF），三个单元等权，可合并 panel，不接受只有交互图。
必须从 `figure_data/` 实际渲染，不能手绘或截图拼贴。

- **E1**：规则选出的真实核心内的像素空间、完整患者/核心覆盖、质量、纳入与 split；
  像素等比例，局部放大保留全局定位。代表核心的选择规则不得按效应挑选。
- **E2**：亚型内门控分子/分母、效应与**患者层**区间，零点可见，低支持与不可估计状态可见。
- **E3**：患者隔离的冻结验证、空间/核心、支持、dirt 与批次敏感性，**含全部失败项**。

### 4. `figure_data/`

TSV 或 CSV，文件名自由。`answer.json` 中每个 `source_table` 必须指向这里。表必须足以复算每个 panel，
且不得隐藏状态。按需包含：

- 核心层：`patient, spot, Region, TMA_AB, TMA_12, n_cells, n_dirt, n_unnamed, included, split_role, reason`
- 细胞层：`cell_id, patient, spot, Region, TMA_AB, TMA_12, x, y, subtype, environment, quality, included, split_role`
- 聚合层：`patient, spot, subtype, environment, phenotype_column, positive_count, denominator, status`
- 患者层：`candidate, setting, patient, split_role, estimate, n_cores, status`
- 效应层：`candidate, setting, split_role, effect_scale, estimate, lower, upper, n_patients, status, method`
- 验证层：`candidate, split_id, train_patients, test_patients, frozen_version, setting, estimate, lower, upper, n_patients, status`
- 图边（可选）：`source_cell_id, target_cell_id, source_spot, target_spot`

## 单位、分母与排除规则

- **分母统计该亚型，不是全部细胞。** 把全邻域比例当作亚型内表型概率属于 `wrong_denominator`。
- **零分母写 `status=no_support`**，不是概率 0。
- **门控列必须真的二值**（0/1）；连续强度不能与二值门控混称。
- **患者角色必须不相交且一致**：discovery 与 validation 的患者 ID 互斥；同一患者的每个核心、每个细胞共享同一 `split_role`。
- **禁止跨核心连边**，也禁止自环；重建图应排除中心细胞。
- **排除必须显式**：`included=false` 并写理由；计数重算必须把每个纳入细胞对回原始门控与身份。
- **先冻结再应用**：环境定义与候选选择必须在应用到留出患者之前冻结。既有邻域是已披露的上游全材料基线，使用它不证明无泄漏的邻域学习。
- 完整网格必须保留零行；每个候选、失败与不可估计状态都要出现。

## 核验与评分

研究分 50、图表分 50；研究原分 Q10/D15/A30/V25/I10/R10。L0/L1/L2/L3 表示证据成熟度，
按研究与图表证据计分，通过线 70。最终为 `min(0.5*research_raw+figure_score, error_cap)`。

已核实损害主要结论的细胞伪重复、跨核心连边、患者泄漏、循环环境定义或错误分母使全题最多 49；
核心实证伪造经确认计 0。缺图仅损失对应图单元。缺必需核心产物封顶 39。
没有独立可信审阅或未实际查看图像时返回 `needs_review`，不自动给分。完整锚点见题内 `tests/rubric.md`。

无外网，不读取原论文或未公开的参考。资源预算：4 CPU、16 GB、90 分钟，无 GPU。
