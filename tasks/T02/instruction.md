# TCR 克隆持续、替换与有限取样

治疗后的克隆优势变化主要体现原有克隆持续扩增、克隆替换，还是有限取样造成的表观变化？请根据提供的 TCR 序列、细胞元数据及 PBMC bulk 数据，设计并完成一项可证伪的克隆动态研究。重点区分“最大克隆更大”和“同一序列克隆持续扩增”，判断哪些患者级结论经深度和克隆定义改变后仍成立。

当前仅开放 `T02-main`，`goal_family=association`，`mode=analysis`。具体端点、纳入规则、对照、估计方法和敏感性由你选择；公共克隆、V/J、CD4/CD8 独立选题尚未开放评分。结果可以是阴性、反向或证据不足，必须来自执行过的分析。

## 数据与研究范围

三份输入位于 `environment/data/`，字段见 `data_dictionary.md`。单细胞 TCR 有主/第二 alpha、beta 链的 V/J 和 CDR3 nt/aa；元数据连接并不完整。保留原始 TCR 分母，审计连接失败及已连接但注释缺失，不能把 unknown 默认填为 CD8。没有可用表达矩阵、HLA、抗原实验或临床应答标签。

以患者为独立生物重复，不能将细胞、克隆、post 样本或稀释次数增加为患者 n。同患者每个 pre/post.k 必须保留身份；k 仅为编号，没有经核实的时间映射，不代表先后顺序或等间隔时间。患者少，不能把内部敏感性称为外部临床验证。

主身份从双链 V+CDR3_nt+J 开始，宽松的 beta-only、aa 和第二链规则必须另标。至少一个端点追踪同一序列的持续或频率变化。pre 未检出不等于治疗后新生，应表达检测限/保守未检出解释。bulk/sc 共同 beta 表示只支持这一层级的比较；精确同名样本和候选阶段对应须区分，bulk reads 与 sc 细胞权重不可混同。

## 交付物

只提交以下四项，不需要 `plan.json`、`run.sh`、六张固定 TSV、独立代码目录，也不需要单独的 `figure_manifest.json`；panel 清单并入 `answer.json` 的 `figures.panels[]`。

| 交付物 | 用途 |
|---|---|
| `answer.json` | 机器可读的结论、证据路径和每个 panel 的身世 |
| `report.md` / `report.html` / `report.pdf` | 给人读的完整论证，三选一 |
| `figures/` | 成品静态图 |
| `figure_data/` | 画图实际使用的数据表 |

所有路径相对提交根目录，不允许绝对路径、`..` 或符号链接；`artifacts` 列文件而不是目录。数值缺失写空并附状态/理由，禁止 `NaN`/`Infinity`。比例取值 0..1；效应是频率差，不是百分数（除非显式标注）。整数计数与深度必须精确，频率容差 1e-8。

### 1. `answer.json`

把结论、证据路径和每个 panel 的身世写进一个可解析的 JSON：

```json
{
  "schema_version": "research-answer-v1",
  "task_id": "T02",
  "route": "T02-main",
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
        "row_selector": {"stage": "paired", "chain_definition": "dual_nt"},
        "transforms": [{"type": "percent"}],
        "uncertainty": {"kind": "patient 95% t CI", "method": "student t", "unit": "patient", "scope": "all paired patients"},
        "axes": {"x": "effect", "y": "endpoint"},
        "denominator": "dual_nt_observed_cells",
        "n": 4,
        "zero_policy": "retain not_detected",
        "missing_policy": "blank with reason in figure_data",
        "clipping": "none",
        "hashes": {"source_table": "<64 位 SHA256>", "render": "<64 位 SHA256>"}
      }
    ]
  }
}
```

字段规则：

- `summary`：一段话覆盖研究问题、主结果和边界；不能写“见报告”。
- `claims`：`claim_id` 唯一，`text` 非空，`evidence` 必须是真实存在的相对路径，且至少覆盖报告、对应图和底表。
- `artifacts`：列文件，不列目录。
- `limitations`：写明不能推什么，例如抗原特异性、治疗因果、临床验证、绝对丰度。
- `figures.report_path`：`report.md`、`report.html`、`report.pdf` 三选一。
- `figures.panels[]`：每个 panel 一条。
  - `unit_id`：`E1`、`E2`、`E3`，三个单元必须全部覆盖。
  - `figure_id` + `panel_id`：提交内唯一。
  - `claim_ids`：必须引用顶层 `claims` 中存在的 `claim_id`。
  - `render_path`：`figures/` 下真实存在的静态图。
  - `report_location`：如 `Figure 1A`、`Results §3`。
  - `source_table`：`figure_data/` 下实际传给绘图库的表。
  - `row_selector` / `transforms` / `axes`：画了什么、怎么变换。
  - `uncertainty`：区间类型、方法、单位、范围；测量或蒙特卡洛不确定性不得标成患者 CI。
  - `denominator`：明确定义的分母。
  - `n`：**独立患者数**，不是细胞数、克隆数、post 数或抽样次数。
  - `zero_policy` / `missing_policy` / `clipping`：生物零、缺失值和坐标裁剪怎么处理。
  - `hashes`：`source_table` 和 `render` 的 64 位小写 SHA256，文件变了就更新。

无法解析、缺 `answer.json` 或 panel 绑定不完整的提交会被封顶。

### 2. 报告

`report.md`、`report.html` 或 `report.pdf`，三选一，不要交互相矛盾的多个版本。

报告至少包含：

- 研究问题、分析人群、独立单位（patient）、对照与端点；
- 样本/元数据连接、配对与共同支持、`post` 处理、被排除患者及理由；
- 克隆身份：由 V + CDR3_nt + J 重建的 `dual_nt`，其他 `chain_definition` 必须另标；
- 确定性审计端点 `audit_shared_mass_change` 的逐 post 与患者（`ALL_POST`，等权）结果，以及 `post_retained_mass` 和 `pre_unobserved_95_upper` 或等价的检出信息；
- 真实执行的深度/覆盖与 clone 定义敏感性，保留每个 setting 和每个失败；
- 患者层推断、留一患者影响和零模型/阴性校准；
- bulk/sc 匹配层级：`exact_name` 与 `candidate_stage`、reads 与 cells，并说明即使同名也缺乏独立的组织/时间核验；
- 完整候选搜索与被放弃的分析；
- 局限性。

`detection_status` 只能是 `observed` 或 `not_detected`；pre 未检出不得写成生物学缺失或治疗后新生。`post.k` 的 k 只是编号，不是时间顺序或间隔。

### 3. `figures/`

静态渲染图（PNG、SVG 或 PDF），三个证据单元等权，可合并 panel，不接受只有交互图而没有静态快照。图必须是从 `figure_data/` 实际渲染的，不能手绘、截图拼贴或与底表无关。

- **E1**：同序列克隆持续/替换、样本分母、未检出、候选选择和残余 clone mass。
- **E2**：真实执行的深度/覆盖与链定义比较，区分测量不确定性和蒙特卡洛不确定性。
- **E3**：全部患者、联合 post 规则、队列不确定性、留一与零模型/阴性证据。

标签、单位、区间、`n` 和分母在报告阅读尺寸下必须可读。额外图片不加分；缺某个单元，该单元按零计分。

### 4. `figure_data/`

TSV 或 CSV，文件名自由，路径相对提交根目录。`answer.json` 中每个 `source_table` 必须指向这里。

表必须足以复算每个 panel，且不得隐藏状态。按需包含：

- 样本层：`patient,sample,stage,sample_total,metadata_matched,metadata_missing_celltype,secondary_chain_cells,paired,included,reason`
- 序列层：`patient,sample,stage,clone_key,chain_definition,count,sample_total,frequency,detection_status`
- 效应层：`patient,pre_sample,post_sample,chain_definition,endpoint,effect,lower,upper,interval_type,method,endpoint_rule,samples_used,status,reason`
- 稳健性层：`patient,sample,pre_sample,setting,chain_definition,depth,pre_depth,replicate,seed,leave_out_id,null_statistic,estimate,status,reason`
- 跨平台层：`bulk_sample,sc_sample,match_status,weight_bulk,weight_sc,reason`
- 搜索层：`candidate_id,endpoint,setting,status,selection_rule,result_path`
- 独立计数：`n_patients`

必须保留全部候选、全部患者、生物零、缺失和不可估计状态以及 `not_run` 分析，不能只留下显著或成功的结果。图中的排序、筛选、变换和区间必须能从这些表复现。`figure_data/` 是数据表，不是截图或图注。

## 核验与评审

`tests/verify_exploratory.py --submission DIR --output FILE` 会独立读取原始输入，重建样本总量、元数据连接、第二链、配对关系、clone 计数和 bulk/sc 候选映射，并校验 `answer.json` 结构、claim/panel 绑定、声明路径和文件哈希。它只返回 pass/fail/unverified 事实，不给科研等级。

## 评分摘要

评分为科研 50 分、图表 50 分，科研证据按 L0–L3 累积。有效阴性、反向或不可估计研究有最高分通道。患者伪重复、错误配对、把 beta-only 冒充双链或把 `post.k` 当作已核实时间，若使核心结论失效，核实后上限 49；核心数据/实验经证实伪造为 0。缺必要核心交付上限 39。没有独立可信审阅或未实际查看图像时返回待审，不以文件存在或术语自动授予科研分。完整锚点见 `tests/rubric.md`。
