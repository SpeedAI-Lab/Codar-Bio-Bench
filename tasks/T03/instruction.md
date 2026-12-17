# 乳腺癌空间组织模式的发现与材料内复制

请提出并完成一项关于细胞状态与局部空间组织的研究：一个在 Xenium 中发现的肿瘤相关/免疫空间模式，能否在另一重复中重现，且不能仅由细胞密度、质量或大尺度组织结构解释？可以研究共定位、排斥、边界梯度或空间生态位。自行选择有依据的状态表示、空间尺度、效应量、竞争解释和失败判据，不要求发现固定的细胞类型或阳性结果。

当前只开放 `route=T03-main`、`goal_family=spatial_association`、`mode=analysis`。以类型转移或 Visium 重构为主的替代题目尚未完成评分映射；本部署仅开放 Xenium 主路线。

## 数据边界

输入位于 `data/extracted/`，字段含义见 `data/data_dictionary.md`。

| 目录 | 测量对象与用途 |
|---|---|
| xenium_rep1、xenium_rep2 | 两个重复均可用；在一个重复上开发，在另一个重复上评价冻结参数；保留真实微米质心、稀疏表达、质量与边界 |
| visium | 按逐文件白名单提供辅助输入，不作为独立复制 |
| chromium_3p、chromium_5p | 按逐文件白名单提供辅助输入，不作为独立复制 |
| scffpe | 按逐文件白名单提供辅助输入，不作为独立复制 |

Xenium 的 Gene Expression 与控制探针/空白码字必须分开。坐标与计数按 cell_id/barcode 连接，不能依赖行顺序。图像引用不代表像素文件实际存在；边界不能恢复像素纹理。Visium 像素与 Xenium 微米不可直接合并；没有已核验的跨平台逐细胞配准或真值标签。

细胞是局部测量单位，空间区块用于依赖校准，重复切片用于材料内复制。两个重复不是两个独立患者；区块 bootstrap 不增加患者数。离线状态定义知识见 `marker_knowledge.md`，可使用其他有证据的定义，不要求照搬示例。

## 研究要求

在报告和 `answer.json` 中声明总体、独立单位、主要终点与尺度、基线/空模型、候选预算、发现/验证角色、信息可用时点、失败标准及冻结版本；不再需要单独的 `plan.json`。发现阶段可探索，但要保存修改历史；在第二重复上评价固定候选与参数，不能重新挑选或重命名后声称复制。两个重复均可直接查看；冻结参数后在第二重复上评价。

执行真实表达状态和空间分析，估计效应与适合空间依赖的不确定性；挑战尺度、质量、密度/组织结构和状态定义。空模型需与问题匹配，例如分区内随机标记。完全打乱空间或随机细胞划分不能自动证明稳健性。保留未分类和不可估计状态；同组 marker 的自我验证不能作为独立证据。

通过非循环基因及实际面板覆盖审计提供适当支持；可使用白名单中的非空间辅助矩阵，但不能称其独立空间复制。解释 Visium 空间输入隔离与配准缺口限制了哪些问题。阴性复制、反向结果、被质量解释或无法可靠注释均为合法结论，前提是完成分析并据此修正解释。

## 交付物

只提交四项，不需要 `plan.json`、`run.sh`、五张固定 TSV、独立代码目录，也不需要单独的 `figure_manifest.json`；panel 清单并入 `answer.json` 的 `figures.panels[]`。

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读的结论、冻结声明、证据路径和每个 panel 的身世 |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证，三选一 |
| `figures/` | 成品静态图 |
| `figure_data/` | 画图实际使用的数据表，并承载原审计表的全部列 |

所有路径相对提交根目录，不允许绝对路径、`..` 或符号链接；`artifacts` 列文件而不是目录。表用 UTF-8 TSV 或 CSV，必须有表头；数值必须是严格有限值，**空单元格表示不可估计，绝不是 0**；稳定键是字符串；额外列允许。

### 1. `answer.json`

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T03",
  "route": "T03-main",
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
        "row_selector": {"replicate": "xenium_rep1", "included": 1},
        "transforms": [{"type": "none"}],
        "uncertainty": {"kind": "spatial-block bootstrap", "method": "block", "unit": "block", "scope": "one repeat"},
        "axes": {"x": "x_um", "y": "y_um"},
        "denominator": "included_cells_in_block",
        "n": 12,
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
- `limitations`：必须区分「材料内重复」与「患者/外部队列泛化」，并说明两重复不是两个独立患者。
- `figures.report_path`：`report.md`、`report.html`、`report.pdf` 三选一。
- `figures.panels[]`：每个 panel 一条。
  - `unit_id`：`E1`、`E2`、`E3`，三个单元必须全部覆盖。
  - `figure_id` + `panel_id`：提交内唯一。
  - `claim_ids`：必须引用顶层 `claims` 中存在的 `claim_id`。
  - `render_path`：`figures/` 下真实存在的静态图。
  - `report_location`：如 `Figure 1A`、`Results §3`。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector` / `transforms` / `axes`：画了什么、怎么变换；坐标必须微米等比例。
  - `uncertainty`：区间/重抽样的类型、方法、单位、范围。空间块区间**不得标成患者 CI**。
  - `denominator`：明确定义的分母。
  - `n`：独立单位数（**空间块数**，不是细胞数、不是患者数）。
  - `zero_policy` / `missing_policy` / `clipping`：生物零、缺失、裁剪与局部放大的处理。
  - `hashes`：`source_table` 和 `render` 的 64 位小写 SHA256，文件变了就更新。

### 2. 报告

`report.md`、`report.html` 或 `report.pdf`，三选一。报告必须覆盖三个等权图证据单元，可合并多 panel，不按图数或软件评分：

- **E1**：两重复真实空间全局覆盖、状态、质量/拒识及主分析范围；微米等比例坐标，局部放大有全局定位，公开抽样。
- **E2**：空间效应、预声明尺度、零模型和敏感性；分母、零点、区块不确定性及失败状态可辨。
- **E3**：冻结候选在发现/验证重复的效应和支持数、非循环基因或跨模态支持/失败；区分复制与辅助证据。

报告还必须给出：发现/验证重复的身份与冻结版本；`coordinate_unit=um`；状态定义与拒识规则；候选预算与修改历史；空模型构造；尺度、质量、密度敏感性；跨模态覆盖审计；以及阴性/失败/不可估计结果。

### 3. `figures/`

静态渲染图（PNG、SVG 或 PDF），三个单元等权，可合并 panel，不接受只有交互图。图必须从 `figure_data/` 实际渲染，不能手绘热点图或截图拼贴。

坐标必须微米等比例（不可拉伸）；颜色标尺、尺度条、状态配色和零点要明确；局部放大必须保留全局定位。E1 需含 `display_weight` / `selection`。

### 4. `figure_data/`

TSV 或 CSV，文件名自由。`answer.json` 中每个 `source_table` 必须指向这里。表必须足以复算每个 panel，且不得隐藏状态。按需包含：

- 样本层：`replicate, n_input, n_matrix, n_matched, n_included, n_unmatched, n_duplicate, n_gene_features, n_control_features, coordinate_unit, selection`
- 细胞层：`replicate, cell_id, x, y, coordinate_unit, state, quality_flags, included, block_id, split_role, frozen_version`
- 效应层：`candidate_id, replicate, split_role, frozen_version, method, scale, scale_unit, numerator, denominator, effect, lower, upper, null_method, n_blocks, n_permutations, status, cell_selection`
- 验证层：`claim_id, candidate_id, replicate, split_role, frozen_version, heldout_genes, reference, effect, lower, upper, support_n, status`
- 跨模态层：`modality, feature_set, n_requested, n_present, n_detected, status, interpretation`

要求：

- `coordinate_unit=um`；`(replicate, cell_id)` 唯一；`included` 为 0/1。
- 被排除的输入细胞必须在样本层审计中交代清楚。
- `cell_selection` 标识纳入的细胞行，例如 `included=1` 或 `included=1;transcript_counts>=50`；选择器字段必须出现在细胞层表里。
- 两个重复必须使用同一批冻结的 `candidate_id` 和定义；失败、反向、阴性结果全部保留。
- `status` 取 `estimated` / `not_estimable` / `not_run`；`not_estimated` 要给理由。
- 跨模态层只放实测覆盖/检出，不能编造细胞配准或准确率。

## 内置空间统计量

内置检查是对照基线，不是唯一方法。使用内置方法时，`effects` 必须给出 `observed`、`null_mean`、`seed`、`block_size_um`，`cell_states` 必须给出 `transcript_counts`。

**`radius_agreement`**：无序边，距离 ≤ scale；分子是同状态边，分母是块内全部 included 边；`effect` = 观测一致率 − 块内置换一致率均值。

**`knn_moran`**：块内有向 k 最近邻，二值 `immune_program` 指示；`numerator = sum((z_i − z̄)(z_j − z̄))`，`denominator = n_edges × mean((z − z̄)²)`，`effect = numerator/denominator − 约束置换均值`。

约定与限制：

- **不能有跨 repeat 的边**；条件化在块内意味着推断限于局部比较。
- 未分类但 included 的细胞：一致率检查算第三状态；Moran 中取 `z = 0`。必须报告这个限制。
- 换用其他空间统计量必须给出公式、图/边约定、边处理方式，以及一段有界的独立重算脚本；未被检查器支持的方法标记 `unverified`，不是自动判零。
- 可选 `state_column` 用于显式提供的扰动标签列。

## 核验与评分

科研原始分 Q10/D15/A30/V25/I10/R10，贡献 50 分；图表贡献 50 分（F1=8、F2=7、F3=6、S1=6、S2=6、U1=5、A1=7、A2=5）。最终为 `min(0.5*research_raw+figure_score,error_cap)`。L0–L3 仅描述从描述性结果、有效主分析、稳健性到冻结确认的证据成熟度，无数值等级封顶；缺必需核心产物封顶 39，核心科学错误封顶 49。严谨阴性结果可以达到 L3。

经核实使主结论失效的空间伪重复、验证泄漏、错误坐标拼接、循环验证或患者级伪推断，封顶 49；确认编造核心影像、配准、标签或实验，得 0。普通缺图局部扣分。没有独立科研评审及实际图像审阅时返回 `needs_review`，不伪造自动科学分数。完整锚点见题内 `tests/rubric.md`。
