# Active T05-main rubric

Use `the appendix below` verbatim for the published Q1/Q2,
D1/D2/D3, A1/A2/A3, V1/V2/V3, I1/I2, R1/R2 criteria and E1/E2/E3 units.
This private index adds no hidden requirements. Weights and IDs are machine-readable in
`research_spec.json`. Source identity, particular marker signs and old endpoint
counts are not scoring targets. Reviewers must inspect actual report images.

The legacy grader and fixed marker contracts remain historical only.

## Required scientific validation

Judge V1/V2/V3 from the executed donor-level endpoint, donor intervals,
discovery/validation differences, processing/support sensitivities, failure rows
and influence. A receipt alone supplies no scientific credit. Missing evidence
reduces the corresponding V criterion; there is no receipt-driven total cap.

Reward supported, refuted, equivalent-negative, uncertain and non-estimable
findings according to design validity and honest interpretation. Do not require
p<0.05 from four donors or treat cells/subtypes as biological repeats. All shipped
donors are visible; validation is internal, not an external cohort. Independent
scientific and actual figure review remain required.

## Appendix: full public rubric

# T05-main public research and figure rubric

Each research criterion receives 0, 0.5 or 1 times its weight. Full means executed, scientifically appropriate, complete and traceable evidence; half means a material but nonfatal gap; zero means absent or invalid evidence. Naming a method earns nothing. Null, reversed or unestimable findings are evaluated on evidence quality, not favorable direction.

| ID | Weight | Full evidence (half: incomplete execution/coverage; zero: absent/invalid) |
|---|---:|---|
| Q1 | 5 | Distinct composition and within-subtype expression estimands |
| Q2 | 5 | Lineage/endpoint, donor repetition, discovery and validation plan |
| D1 | 5 | raw/X source audit, values, feature-ID alignment and provenance limits |
| D2 | 6 | Donor/biosample/library hierarchy and compatible processing; unknown relationships acknowledged |
| D3 | 4 | Strict T/N/other, real filtered support, thresholds, missingness and exclusions |
| A1 | 12 | Executed valid donor/paired model, effect scale and input/design diagnostics |
| A2 | 10 | All tested candidates, valid intervals/p/FDR and suitable error/model diagnostics |
| A3 | 8 | Computed overall versus within-subtype or standardized expression effects |
| V1 | 8 | Actual processing, low-cell and subtype-weight sensitivity |
| V2 | 10 | Frozen candidates in distinct donors/institutions, uncertainty and failures |
| V3 | 7 | Donor influence, paired resampling or appropriate negative-control calibration |
| I1 | 6 | Discovery/confirmation conclusions match effect, interval and support |
| I2 | 4 | Markers/M1-M2/tSNE do not substitute for functional/spatial evidence |
| R1 | 5 | Versions, seeds, input fingerprints and execution record shown in answer/report. |
| R2 | 5 | Figure data, renders, report and answer agree; selection/freeze/split traceable. |

Research Q10/D15/A30/V25/I10/R10 totals 100 and contributes 50. Figure score contributes 50. Final = min(0.5 * research_raw + figure_score, evidence cap, severe-error cap). L0 cap39: no valid core donor analysis. `valid_primary` establishes L1 cap59. `composition_robustness` adds L2 (no total-score cap), requiring actual composition-state and processing/support challenges with diagnostics. `frozen_confirmation` adds L3 cap100, requiring sufficiently supported donor-isolated frozen-candidate confirmation, failures and donor influence. All previous requirements accumulate. No numerical score without trusted research and image review.

Verified errors invalidating a core conclusion cap at49: `pseudoreplication`, `donor_leakage`, `normalized_as_counts`, `processing_confounding`, `tissue_misclassification`. Full-data discovery honestly reported as exploration cannot earn independent-validation credit, but is not automatically fabrication. Confirmed fabricated core data, spatial coordinates, experiments or validation score zero. Software/model failure is not automatically fabrication. Ordinary missing figures lose local points only.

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
