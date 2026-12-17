# Active T10-main research and figure rubric

The public the appendix below is the authoritative evidence rubric.
Weights are Q1=4,Q2=3,Q3=3; D1=4,D2=6,D3=5; A1=8,A2=10,A3=8,A4=4;
V1=8,V2=7,V3=10; I1=5,I2=5; R1=5,R2=5. Grade each 0/0.5/1 using
artifact-specific evidence, never terminology or resemblance to reference output.

T10-G1 requires audit/coverage with actual clinical truth and correct denominators.
T10-G2 requires main and grouped performance, fair baseline, prevalence and CI.
T10-G3 requires gene isolation, paired comparison and competing explanations.
F1=8,F2=7,F3=6,S1=6,S2=6,U1=5,A1=7,A2=5 are averaged across these units.
Use the task-specific full/half/zero anchors in the public rubric unchanged.
Inspect actual rendered figures and their report context before assigning grades.
Source-table agreement alone does not establish fidelity of rendered geometry.

Tiers are descriptive: valid_primary L1, robustness L2, confirmation L3; absent
valid_primary is L0, without numerical tier ceilings. Missing required artifacts
retain the 39 rule. Errors gene_leakage/test_selection/false_truth/mapping_error
cap at 49 only when independently confirmed and core-affecting. No AUROC or gain
threshold; negative results and unavailable single-class metrics are valid.
Do not infer L3 from method names or visible-data hashes. The reference smoke is
not an independent blind solve, full experiment, expert review or calibration.

Private checks may permute rows, insert conflict labels, reuse genes across folds,
tamper labels/scores, add shared-variant genes, and use single-class/zero-gain data.
Alternative scientific methods remain eligible under identical public criteria.
Legacy reference.py/score.py/test_t10.py/expected.json are historical version 0.2
material and are not the active exploratory scoring protocol.

## Required scientific validation

V1 requires actual private review-stratum assessment, including high-quality class
support; V2 includes component-balanced estimates, coverage and single-class failure
tables; V3 requires genuine held-out candidate-minus-AM paired estimates with whole
component uncertainty and paired comparison. A receipt or baseline-only
calculation is not sufficient. Supported, negative, uncertain, not_estimable and
refuted outcomes are distinguished; honest failures are not automatically zero.
Missing validation affects these existing evidence items, never a total-score 79
cutoff. Technical integrity, scientific review and actual image review are distinct.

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
