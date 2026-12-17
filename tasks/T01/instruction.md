# 肺癌图谱：免疫组成差异能否跨研究复现？

完成一项原发肿瘤与瘤旁组织的免疫组成研究：哪些差异具有可重复证据，哪些受供体、研究来源或分母选择影响？路线为 `T01-main`，`goal_family=association`，`mode=analysis`。自行确定可证伪问题、分析人群、候选、估计对象、方法和推翻主结论的条件。有效阴性、反向或不可推广结果同样可获满分。

输入 `data/core_atlas.h5ad` 的 obs 提供 sample、donor_id、dataset、study、origin、platform 和细胞注释，详见 `data/data_dictionary.md`。主对照为 `tumor_primary` 对 `normal_adjacent`；`normal` 是另一健康正常参照，必须单列，不得静默合并。转移灶或突变只能作为标明支持边界的辅助问题。当前仅开放本主路线，表达机制、整合质量或突变目标没有替代主榜映射。

独立生物学单位是供体。处理同供体重复样本、研究内共同支持及组成约束；dataset 不等于独立 study。全细胞与免疫内分母回答不同问题，声明主分母并实算另一分母敏感性。真实零比例应保留，无分母或未估计不能填零。全部候选、稀疏研究和失败结果均须可审阅，并合理控制多重探索。公开图谱上的研究留一属于内部迁移/影响评估，不能声称是外部验证。预计算全图谱嵌入也不保证新患者无泄漏。只读元数据即可完成本题，无需下载、GPU或加载混合平台表达层；矩阵名称不证明原始UMI。

## 交付物

只提交以下四项，不需要 `plan.json`、`run.sh`、四张固定 TSV 或单独代码目录：

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读的结论和图表索引 |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证 |
| `figures/` | 成品图 |
| `figure_data/` | 画图实际使用的数据 |

所有路径相对提交根目录，不允许绝对路径、`..` 或符号链接；`artifacts` 列文件而不是目录。

### 1. `answer.json`

用途：把结论、证据路径和每张图的身世写成一个机器可读文件。它必须能被 JSON 解析，并包含以下结构：

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T01",
  "route": "T01-main",
  "mode": "analysis",
  "summary": "一段话回答研究问题",
  "claims": [
    {
      "claim_id": "C1",
      "text": "结论文字",
      "evidence": ["report.md", "figures/E1.png", "figure_data/E1.tsv"]
    }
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
        "row_selector": {"denominator_kind": "all_cells"},
        "transforms": [{"type": "percent"}],
        "uncertainty": {"kind": "95% CI", "method": "donor t", "unit": "donor", "scope": "all paired donors"},
        "axes": {"x": "estimate_pp", "y": "cell_type"},
        "denominator": "all_cells",
        "n": 42,
        "zero_policy": "retain biological zeros",
        "missing_policy": "blank with reason in figure_data",
        "clipping": "none",
        "hashes": {
          "source_table": "<64 位 SHA256>",
          "render": "<64 位 SHA256>"
        }
      }
    ]
  }
}
```

字段说明：

- `summary`：一段话总结研究问题、主结果和边界；不要只写“见报告”。
- `claims`：每条结论有唯一 `claim_id`、`text` 和 `evidence`；`evidence` 必须是真实存在的相对路径，至少覆盖报告、对应图和底表。正向结论没有证据会被扣分。
- `artifacts`：列出报告、图和 `figure_data` 的实际文件；列文件，不列目录。
- `limitations`：明确不能下什么结论，例如不能从组成关联推断因果、绝对丰度、表达机制或临床预测。
- `figures.report_path`：报告路径，必须是 `report.md`、`report.html` 或 `report.pdf` 之一。
- `figures.panels[]`：每个 panel 一条记录，字段含义如下：
  - `unit_id`：只能是 `E1`、`E2`、`E3`。
  - `figure_id` + `panel_id`：在当前单元内唯一。
  - `claim_ids`：必须引用顶层 `claims` 中存在的 `claim_id`。
  - `render_path`：`figures/` 下真实存在的静态图。
  - `report_location`：图在报告中的位置，例如 `Figure 1A`、`Results §3`。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector`：用了源表的哪些行/列。
  - `transforms`：百分比、log、归一化等变换。
  - `uncertainty`：区间类型、方法、单位、范围，例如 donor-level 95% t CI。
  - `axes`：x/y 轴字段或含义。
  - `denominator`：`all_cells`、`immune_cells` 或其他明确定义。
  - `n`：独立样本数，通常是 donor 数；不是细胞数。
  - `zero_policy` / `missing_policy` / `clipping`：生物零、缺失/不可估计、坐标裁剪怎么处理。
  - `hashes`：`source_table` 和 `render` 的 64 位小写 SHA256；文件变了就更新。
- 无法解析、缺 `answer.json`、缺报告或缺关键 panel 文件的提交按 0 或相应封顶处理。

### 2. 报告：`report.md` / `report.html` / `report.pdf`

用途：给人读的完整论证。三选一，不要同时交多个互相矛盾的版本。

报告至少包含：

- 研究问题、分析人群、独立单位（donor）、主对照和 estimand；
- 数据与样本处理：donor/sample/study 映射、配对与共同支持、`normal` 单列、平台/来源处理；
- 分母、零、缺失、不可估计和筛选前后审计；
- 方法：供体层聚合、效应模型、区间、多重性、敏感性；
- 结果：全部候选的效应、区间、独立 n、跨研究一致性、异质性和失败状态；
- 局限性：不能声称因果、绝对丰度、外部验证或临床预测。

报告必须真实嵌入结论相关图，不能写“见图附件”或放占位符。报告中的数字、图、`figure_data/` 和 `answer.json` 必须一致；`report_location` 要能定位到具体章节或图号。负结果、反向结果、不可估计和未执行状态必须保留，不能只报告显著结果。

### 3. `figures/`

用途：放最终渲染的静态图，供评审直接查看。

- 支持 PNG、SVG、PDF；不接受只给交互图而没有静态快照。
- 图必须是从 `figure_data/` 实际渲染出来的，不是手绘、截图拼贴或与底表无关的示意图。
- 三个证据单元等权，可拆 panel 或合并 panel：
  - **E1**：各研究的组织/平台支持、供体配对与筛选范围；健康 `normal` 单列；区分零、缺失和不可比。
  - **E2**：全部候选的供体组成差异、效应、区间、独立 n 与分母；UMAP 或 pooled 细胞计数不能代替主分析。
  - **E3**：固定候选的跨研究结果和定量敏感性，包括相反、失败、不可估计和未执行状态。
- 图在报告阅读尺寸下应能看清标签、单位、区间、n 和分母；坐标轴和颜色含义要明确。
- 额外图片不会加分；缺少某个证据单元的图，该单元按缺失处理。

### 4. `figure_data/`

用途：保存画每张图时实际使用的数据，让评审能从表复算图。

- 使用 TSV 或 CSV；文件名自由，路径相对提交根目录。
- `answer.json` 中每个 panel 的 `source_table` 必须指向这里的真实文件。
- 表里要包含画出该 panel 所需的行和列，例如：`cell_type`、`denominator_kind`、`study`、`origin`、`estimate`、`lower`、`upper`、`n_donors`、`status`、`zero_policy`、`missing_reason`，以及必要的 `numerator`/`denominator`。
- 必须保留全部候选、全部 study、生物零、缺失、不可估计和未执行状态；不能只留下显著或成功的结果。
- 图中的排序、筛选、变换、缺失值和区间必须能从 `figure_data/` 对上；如果表变了，更新 `answer.json` 里的 `hashes.source_table`。
- `figure_data/` 是数据表，不是报告截图或图片说明。

## 证据单元

三个证据单元等权，可使用等价图形或合并 panel：

- E1：各研究的组织/平台支持、供体配对与筛选范围，健康正常单列，区分零、缺失和不可比。
- E2：全部候选的供体组成差异、效应、区间、独立 n 与分母；UMAP 或 pooled 细胞计数不能代替主分析。
- E3：固定候选的跨研究结果和定量敏感性，包括相反、失败、不可估计和未执行状态。

## 评分摘要

科研原分 Q10/D15/A30/V25/I10/R10，科研折合 50 分、图表 50 分。总分为 `min(0.5*research_raw+figure_score,applicable_error_cap)`。图表 50 分的八个 criterion 权重为：F1=8、F2=7、F3=6、S1=6、S2=6、U1=5、A1=7、A2=5；E1/E2/E3 三个证据单元等权。L0 描述性分析；L1 有效供体分析；L2 增加两项实算稳健性及探索控制；L3 增加真实 study 隔离、固定候选、全部研究及异质性/失败分析和供体层不确定性。L0–L3 仅描述证据成熟度，不设数字层级封顶；必要核心交付缺失封顶 39、经核实核心错误封顶 49 的规则保留。复杂模型或显著发现不自动升级。

经核实使核心结论失效的细胞伪重复、同供体泄漏、错误研究独立性或隐瞒正常对照合并封顶 49。经输入及重跑证实的核心证据伪造为 0；普通缺图、错标签或无法重跑不等于伪造。评测由 LLM judge 按评测器持有的 rubric 进行；评测器会记录是否实际检查了图像，未实际检查时 figure review 为 `needs_review`，不能假装完成了视觉评分。资源预算 4 CPU、32 GB、300 分钟；参考容器科学校准不等于独立验收，独立盲解和科研/图像评分校准仍待完成。
