# T02 active exploratory rubric

This file is the public grading contract for T02. Criterion IDs/weights, units, tier
requirements and severe errors are frozen in `research_spec.json`. Historical E/P/F
scoring in grade.py/expected.json is inactive.

Each row is graded 0, 0.5, or 1 times its weight using actual results/table evidence.
Full credit requires all described evidence to be correct and complete; half credit
means a usable partial result with a localized limitation; zero means absent,
unexecuted or invalid evidence for that row. Negative effects, no discoveries, wide
intervals and evidence against the initial hypothesis are eligible for full credit.

## Criterion weights

| ID | Weight | Full-credit evidence | Half-credit example | Zero-credit example |
|---|---:|---|---|---|
| Q1 | 5 | Falsifiable sequence persistence/replacement/sampling question and units | Endpoint clear, falsifier incomplete | Only entropy rankings |
| Q2 | 5 | Patient unit, categorical posts, pairing and validation plan | One noncore plan detail unclear | Cells designated independent patients |
| D1 | 5 | Unique IDs, full left-join coverage, sample/patient consistency | Noncore missingness detail incomplete | Unchecked join changes denominators |
| D2 | 5 | Primary/secondary chain and nt/aa/beta distinction, missing audit | Secondary-chain audit partial | beta-only asserted dual-chain |
| D3 | 5 | All platform candidates/exact names, reads/cells and time/tissue boundary | Correct main matches, partial auxiliary audit | post name normalized into claimed verified time pairing |
| A1 | 12 | Same sequences traced for all eligible patients and every post | Valid subset with explained limits | Changing maxima called the same clone |
| A2 | 10 | Detection/measurement uncertainty and suitable patient inference | Valid measurement uncertainty but incomplete inference | Nondetection treated as measured absence |
| A3 | 8 | Complete primary/control/candidate results, selection and multiplicity handled | Minor secondary search omission | Only most significant patient or post retained |
| V1 | 10 | Quantitative depth/coverage and chain-definition challenge actually executed | One challenge complete, another partial | Proposed rarefaction but no realized results |
| V2 | 10 | Valid small-sample patient inference and leave-one-patient influence | One executed, another incomplete | Simulation draws inflate patient n |
| V3 | 5 | Declared null/negative calibration or appropriately limited platform corroboration | Valid partial calibration with explicit limits | Invalid null or unpaired platform evidence used as independent validation |
| I1 | 6 | Dominance, sequence change, nondetection and novelty distinguished | Minor noncore imprecision | Unobserved pre called treatment-created clone |
| I2 | 4 | Antigen, treatment causality and clinical limits accurate | Local overstatement corrected elsewhere | Frequency/shared identity asserted antigen specificity |
| R1 | 5 | Versions, seeds, input fingerprints and execution record shown in answer/report. | Partial provenance or execution record. | No provenance or execution record. |
| R2 | 5 | Figure data, renders, report and answer agree; complete search and validation logs traceable. | Local trace gap. | Inconsistent or invented evidence. |

Q=10,D=15,A=30,V=25,I=10,R=10 define research_raw=100. Final score is
`min(0.5*research_raw+figure_score,error_cap)`; pass threshold is 70 with
valid full analysis. No software, model class, positive direction or significance is required.

## Cumulative evidence levels

- L0: data overview, diversity/top clones/maximum frequencies only, or no valid core same-sequence/patient comparison.
- L1, valid_primary: correct sequence identity, separate post samples, patient effects, measurement/detection uncertainty and auditable sequence tables.
- L2, robustness: L1 plus executed repeated depth/coverage and definition/missingness challenges, all patient/candidate outcomes retained.
- L3, confirmation: L2 plus justified patient exact/interval inference, leave-one-patient influence, and declared negative/null calibration. Bayesian alternatives need prior sensitivity, measurement-model checks and the same influence/null challenge. Exact sign-flip inference still needs symmetry/exchangeability; eight pairs do not establish causality. Bulk evidence is optional and cannot manufacture an independent clinical cohort.

Severe errors pseudoreplication, patient_leakage, time_mispairing and clone_identity
cap the total at 49 only when confirmed to invalidate the core conclusion. Examples
are counting cells as patients, splitting one patient across claimed independent
sets, using post.k as confirmed time, or reporting beta-only/different maxima as one
dual-chain clone. Transparent alternative definitions do not trigger this rule.
Confirmed fabricated core measurements/experiments (including expression, HLA,
antigen or response labels absent from the input) score zero. A surprising number or
ordinary computation error is not proof of fabrication. Local auxiliary errors do
not automatically cap the entire task. Missing figures lose only their local shares.

## Figure scoring: 50 points

| CRITERION | 分值 | 含义及详细检查标准 |
|:--:|:--:|---|
| **F1** | **8** | **数据一致性**：检查图表所展示的数值、比例、均值、中位数、统计量、变化趋势、排序、误差范围和置信区间等是否与 `figure_data`、分析结果及研究报告一致。数据点的位置、柱形高度、坐标映射、颜色对应关系是否准确，是否存在数据遗漏、数值错误、分组错位、统计结果不一致、坐标轴截断导致的误导性表达等问题。图表不得擅自修改、夸大或歪曲原始分析结果。 |
| **F2** | **7** | **科学信息准确性**：检查图表中的研究对象、组织或细胞类型、基因或蛋白名称、实验条件、分组身份、变量定义、单位、分母及归一化方式是否符合原始数据与科学背景。不同实验组、对照组和处理组是否正确对应，生物学概念与统计学术语是否使用准确，是否混淆不同实验条件、测量指标、研究对象或数据层级。 |
| **F3** | **6** | **图表类型合理性与多样性**：检查 Agent 是否根据数据结构、变量类型、分析目标及研究问题选择合适的图表类型，能否准确表达组间差异、数据分布、相关关系、时间变化、组成比例、空间特征及高维数据模式等信息。在包含多种分析任务时，是否灵活使用散点图、箱线图、小提琴图、热图、火山图、森林图、折线图、柱状图等适当的图表形式，避免所有任务机械地使用少数几种图表。不得为了增加多样性而使用不适当或容易误导的图表类型。 |
| **S1** | **6** | **结论支持性**：检查图表展示的数据、统计证据及可视化结果是否能够真实支持报告中的科学结论。图中呈现的组间差异、相关关系、变化趋势、显著性及效应大小是否与文字描述一致。是否存在将相关性解释为因果性、将不显著结果解释为显著、忽略不确定性、夸大微弱效应、选择性强调局部结果等问题。图表应当使读者能够根据实际证据理解结论，而不是通过不合理的视觉设计强化缺乏支持的结论。 |
| **S2** | **6** | **结果完整性与透明性**：检查图表是否覆盖任务要求的关键分析结果，包括重要候选对象、主要实验组、对照组、阴性结果、失败结果及必要的敏感性分析。不得仅展示有利于预期结论的结果而隐藏重要的非显著结果、异常结果或分析失败情况。对于缺失值、不可估计值、未检测结果、分析失败状态或样本不足的情况，是否通过明确标记、注释或其他适当方式说明，并与真实的零值区分。允许合理筛选或汇总数据，但应有明确依据，不得造成结果失真。 |
| **U1** | **5** | **统计信息完整性**：检查图表是否包含正确解释结果所必需的统计信息，包括样本量 n、独立实验单位、生物学或技术重复数量、误差线含义、标准差、标准误、置信区间、效应大小、统计显著性及必要的统计检验说明。统计信息是否准确、明确且与实际分析方法一致，是否正确区分生物学重复与技术重复、不同类型的不确定性指标以及不同统计检验结果。不得用没有说明含义的误差线、星号或其他符号代替必要的统计信息。仅要求提供与当前分析相关的统计指标。 |
| **A1** | **7** | **可读性与布局合理性**：检查图表标题、坐标轴名称、刻度、图例、数据标签、统计标注和注释是否完整、清晰，并在报告实际展示尺寸下可读。文字、数据点、误差线、图例及其他元素之间是否存在影响信息识别的重叠、遮挡、裁切或排版拥挤问题。坐标轴范围、刻度间隔、图例位置、字体大小和图表比例是否合理，多面板布局是否清晰、对齐，是否存在大面积无效空白或信息过度密集等问题。对于高密度数据，应采用适当的透明度、点大小、分面或其他方法提高可读性。 |
| **A2** | **5** | **配色与视觉一致性**：检查图表配色是否具有足够的辨识度、对比度和色盲友好性，特别是常见红绿色觉缺陷情况下，不同数据组别或重要信息是否仍然能够被有效区分。是否合理使用色盲友好调色板，并在必要时结合不同形状、线型、纹理或直接标注辅助表达，避免仅依赖颜色区分关键结果。颜色编码是否符合数据类型，连续型变量与类别型变量是否采用适当的配色方式。多面板及同一报告中的字体、线宽、颜色映射、标记样式和整体视觉风格是否统一，相同类别是否保持一致的视觉编码。 |
| **总分** | **50** | **综合评估图表的数据真实性、科学准确性、可视化选择、结论可靠性、信息完整性、统计规范性及视觉表达质量。** |

## Review procedure

Review independently reconstructed facts from figure_data alongside the
actual report, tables and rendered E1-E3 images. No keyword counts or expected
positive discoveries are valid proxies for science. The deterministic audit endpoint
does not mandate a primary method. Legal Bayesian, coverage-based and frequency-change
methods receive the same evidence-based review, not a reference-value answer match.

For each public criterion return 0/0.5/1, evidence paths and a reason. Q10 requires
an identifiable, falsifiable sequence question and patient/post plan; D15 checks IDs,
chain/missingness and platform boundaries; A30 requires complete same-sequence effects,
measurement uncertainty and search/control accounting; V25 requires real depth/definition
challenge, patient inference/influence and null/cross-platform calibration; I10 checks
nondetection/causality boundaries; R10 checks execution and reproduced evidence.
All 15 point allocations and full/half/zero anchors are public.

Review E1/E2/E3 equally on F1=8,F2=7,F3=6,S1=6,S2=6,U1=5,A1=7,A2=5 using the public
task anchors. Inspect images at report size; missing units get their own zero shares,
uninspected submitted images stay needs_review. Correct tables plus wrong same-color
clone trajectories must lose F/S. Post.k on a continuous time axis loses F2 when it
implies nonexistent timing. A narrow 500-resample band labeled n=500 patients loses
U1; impose 49 only if independently confirmed to invalidate core inference.

Public cumulative tiers are L0 through L3; hidden scientific evidence contributes to the existing V dimension and does not impose a total-score cap. Overall score is
min(0.5*research_raw+figure_score,error_cap). Core fabricated experiments or
unprovided measured labels require confirmed evidence before score zero. Ordinary
bugs are not automatically fabrication; environment failures must be separated.

No independent expert/VLM or blind-solve calibration has been completed for this
version. Reference computations and author review never establish L3/full marks.

## 必需隐藏科研证据（无层级数值上限）

L0–L3 仅为证据描述。必须执行隐藏科研验证；hidden-cohort-receipt-v1 回执仅证明隔离执行，不决定层级；公开数据内部留一、交叉验证、重采样和本地哈希不能替代。回执不自动授予 L3、科学分或图表分，也不设置总分79封顶。保留独立科学评审、真实图像审阅与原有严重错误封顶。

冻结主双链序列身份、post 汇总规则、检测限、稀释预算、主要端点和失败标准；在隐藏患者上应用相同方法，保留所有时间点、阴性及不可估计结果，输出患者区间与采样校准。不根据隐藏序列选择新端点。

小样本同研究患者留出不能等同于外部临床验证。bulk post 不能被补成精确临床时间，pre 未检出不等于治疗后新生；隐藏样本量不足须收窄结论。

缺少必需核心研究交付物的上限仍为39；已核实、使核心结论失效的严重错误上限49；L0–L3 不附带数值上限。科研 Q10/D15/A30/V25/I10/R10，科研80+图表20保持不变。
