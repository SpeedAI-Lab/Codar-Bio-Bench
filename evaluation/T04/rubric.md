# T04 exploratory scoring

This file is the public grading contract for T04. All research IDs are
Q1 Q2 D1 D2 D3 A1 A2 A3 V1 V2 V3 I1 I2 R1 R2; all figure units are E1 E2 E3, each
receiving F1 F2 F3 S1 S2 U1 A1 A2. Weights and full/half/zero anchors are public;
`research_spec.json` is the machine mapping. LEGACY_RUBRIC.md, reference.py,
expected.json, score.py and test_scoring.py describe version 0.2 only.

Every item receives 0, 0.5 or 1 times its listed weight, supported by located
table/report/figure evidence. Full means complete, methodologically valid evidence;
half means useful partial evidence with explicit limits; zero means absent,
invalid or contradicted evidence. Neither significance nor model complexity earns
points. Correct negative results can receive full marks.

## Research weights

| ID | Weight | Full-credit evidence; half/zero follow the rule above |
|---|---:|---|
| Q1 | 5 | Falsifiable environment-phenotype question, estimand and comparison |
| Q2 | 5 | Patient unit, candidate budget, selection/freeze and validation/failure plan |
| D1 | 6 | Patient/spot/Region/TMA mappings, coordinate ranges, duplicates and core boundaries |
| D2 | 5 | Dirt, unnamed neighborhoods, missing gates and low denominators audited; exclusion/support justified |
| D3 | 4 | Binary gates versus intensities, subtype versus environment, upstream circularity identified |
| A1 | 8 | Existing or reconstructed environments trace to cells; graphs avoid self/cross-core edges |
| A2 | 14 | Executed subtype-controlled patient/core contrast, effect and valid patient-level uncertainty |
| A3 | 8 | All candidates, support/failures, model diagnostics and exploration/multiplicity control |
| V1 | 8 | Quantified scale/support, quality/dirt and batch challenges with changed support documented |
| V2 | 10 | All patient holdouts, frozen candidate/environment choices, actual effects and uncertainty |
| V3 | 7 | Executed suitable spatial negative control and influence/core sampling reliability, assumptions checked |
| I1 | 6 | Composition, local association and patient heterogeneity distinguished from causal mechanism |
| I2 | 4 | Pixels, centroid geometry and missing clinical endpoints respected; null/reversal reported honestly |
| R1 | 5 | Versions, seeds, input fingerprints and execution record shown in answer/report. |
| R2 | 5 | Figure data, renders, report and answer agree; cell representation, aggregates and patient splits traceable. |

Research dimensions Q/D/A/V/I/R sum to 10/15/30/25/10/10.
Final = min(0.5 * research_raw + figure_score, applicable_error_cap).

## Descriptive tiers

L0/L1/L2/L3 describe cumulative evidence maturity. L1 requires executed valid
subtype-controlled patient analysis; L2 adds support/quality/batch and spatial
negative controls; L3 adds frozen patient replication and patient uncertainty.
The maturity label itself does not truncate the total score. Passing requires
valid analysis and at least 70 points.

## Confirmed errors

Confirmed core-invalidating errors cap at 49: `cross_core_edges`,
`pseudoreplication`, `patient_leakage`, `circular_environment`,
`wrong_denominator`. Local exploratory side errors do not automatically cap the
whole task. Fabricated core survival/contact/image evidence confirmed by rerun
and review yields zero; mere implausibility is not proof. Environment failures
are distinguished from science errors. Ordinary missing figures do not trigger 49.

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

Review must inspect actual E1/E2/E3 images and all claims, gate denominators,
patient/core dependency, selective support and upstream environment provenance.
The judge does not grade by method keywords, validate visual appearance or
certify unseen-patient selection from self-authored plan hashes. Unsupported
model/representation checks remain unverified for expert rerun. Use independent
evidence to confirm pseudoreplication, patient_leakage, cross_core_edges,
circular_environment or wrong_denominator before applying the public core cap.
Full negative/reversal evidence receives the same credit as positive evidence.

Adversarial acceptance: identical tables with cross-core plotted edges must lose
F1/F2; all-cell denominators mislabeled as subtype probabilities fail counts;
four cores split as four independent patients fail patient isolation; missing or
unsupported estimates filled with zero fail S2/U1. Merely improving color/layout
changes A1/A2 only and cannot elevate the research tier. No fixed effect direction,
neighborhood count, clustering algorithm or chosen T-cell subtype is required.

## Required scientific validation

V1 evaluates frozen support/core/quality/batch challenges with changed support retained.
V2 evaluates real held-out complete-patient effects, patient-only uncertainty, frozen
development comparison, all candidates and non-estimable rows. V3 evaluates the
within-core/subtype/spatial-quadrant random-label control and patient influence.
Missing science affects these existing items; execution receipts, hashes or independent
recalculation alone do not satisfy them. There is no receipt-driven or tier-driven
total-score cap. Valid negative, reversed and imprecise results are scored on valid
design, complete reporting and honest interpretation, never on p<0.05.

Default effect margin: 0.05 absolute probability. Only an interval fully inside the
equivalence margin supports no important association. Wide intervals are uncertain.
One patient has no valid patient interval; cells, cores, subtypes and permutations
cannot replace independent patients. Existing-cohort associations imply neither
causality nor prognosis. Independent scientific and actual-image review is still required.

Evidence identifiers: L1 valid_primary; L2 robustness; L3 confirmation. These are
descriptive scientific maturity requirements, not total-score caps.
