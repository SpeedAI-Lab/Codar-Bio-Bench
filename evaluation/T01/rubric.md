# T01-main public rubric

Each item is graded 0 / 0.5 / 1 times its weight: complete, correct, executed
evidence / localized incompleteness with a defensible core / absent,
unverifiable, or invalid evidence. Cite artifacts for credit. Valid null,
reversed, or nontransportable results can receive full credit. Method names and
positive findings earn no bonus.

| ID | Weight | Full-credit evidence                                                                    |
| -- | -----: | --------------------------------------------------------------------------------------- |
| Q1 |      4 | Distinguish primary, adjacent and healthy normal; precise estimand.                     |
| Q2 |      6 | Falsifiable question, comparator, candidate scope and declared validation/failure rule. |
| D1 |      6 | Sample/donor/study mapping, pairing and common support.                                 |
| D2 |      5 | Traceable denominator, zeros, missingness, platform and source handling.                |
| D3 |      4 | Annotation/layer suitability and before/after selection audit.                          |
| A1 |     12 | Executed valid donor-level paired or within-study effect model.                         |
| A2 |     10 | All candidates, uncertainty and appropriate multiplicity handling.                      |
| A3 |      8 | Within-study support, compositional closure and diagnostics.                            |
| V1 |      8 | Quantitative denominator/depth/filter sensitivity.                                      |
| V2 |     10 | True-study isolation or equally strong independent-donor validation.                    |
| V3 |      7 | Heterogeneity, influence, controls or resampling calibration.                           |
| I1 |      6 | Evidence separates stable, unstable and inestimable results.                            |
| I2 |      4 | No causality or absolute abundance claimed from composition association.                |
| R1 |      5 | Versions, seeds, input fingerprints and execution record shown in answer/report.        |
| R2 |      5 | Figure data, renders, report and answer agree.                                          |

Q/D/A/V/I/R sum to 10/15/30/25/10/10. Final score is
min(0.5*research_raw+figure_score,applicable_error_cap).

L0: description without valid donor inference. L1 (`valid_primary`):
valid executed primary comparison with population, denominator, effect and
uncertainty. L2 (`targeted_robustness`): L1 plus two actual targeted
robustness checks and controlled exploration. L3 (`study_confirmation`):
L2 plus fixed candidates, true-study holdout/leave-one results for all studies,
heterogeneity/failures, justified donor-level intervals and executed null checks.
Opposite effects do not automatically block L3. Tiers are descriptive, without
numerical score ceilings; sophisticated software is not evidence. Missing
required core artifacts retains the separate cap 39 rule; verified
core-invalidating errors retain cap 49.

Core-invalidating verified cell_pseudoreplication, donor_leakage,
study_support_confusion or hidden_control_merge impose cap 49. Transparent
secondary pooling is allowed. Verified fabrication of core donors/layers/results
or p-values yields 0. Rerun failure, ordinary errors or missing figures are not
fabrication. Unavailable trusted research review means needs_review and
analysis_score=null.

## Figure scoring: 50 points

E1 support/pairing, E2 donor effects and E3 validation/sensitivity are equally
weighted under all eight criteria below. For each criterion average the three
0/0.5/1 grades and multiply by its weight. A missing unit gets zero for its share;
no N/A redistribution. Review actual rendered report images and structural facts.

|   CRITERION   |     分值     | 含义及详细检查标准                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| :------------: | :----------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|  **F1**  | **8** | **数据一致性**：检查图表所展示的数值、比例、均值、中位数、统计量、变化趋势、排序、误差范围和置信区间等是否与 `figure_data`、分析结果及研究报告一致。数据点的位置、柱形高度、坐标映射、颜色对应关系是否准确，是否存在数据遗漏、数值错误、分组错位、统计结果不一致、坐标轴截断导致的误导性表达等问题。图表不得擅自修改、夸大或歪曲原始分析结果。                                                                                                         |
|  **F2**  | **7** | **科学信息准确性**：检查图表中的研究对象、组织或细胞类型、基因或蛋白名称、实验条件、分组身份、变量定义、单位、分母及归一化方式是否符合原始数据与科学背景。不同实验组、对照组和处理组是否正确对应，生物学概念与统计学术语是否使用准确，是否混淆不同实验条件、测量指标、研究对象或数据层级。                                                                                                                                                               |
|  **F3**  | **6** | **图表类型合理性与多样性**：检查 Agent 是否根据数据结构、变量类型、分析目标及研究问题选择合适的图表类型，能否准确表达组间差异、数据分布、相关关系、时间变化、组成比例、空间特征及高维数据模式等信息。在包含多种分析任务时，是否灵活使用散点图、箱线图、小提琴图、热图、火山图、森林图、折线图、柱状图等适当的图表形式，避免所有任务机械地使用少数几种图表。不得为了增加多样性而使用不适当或容易误导的图表类型。                                          |
|  **S1**  | **6** | **结论支持性**：检查图表展示的数据、统计证据及可视化结果是否能够真实支持报告中的科学结论。图中呈现的组间差异、相关关系、变化趋势、显著性及效应大小是否与文字描述一致。是否存在将相关性解释为因果性、将不显著结果解释为显著、忽略不确定性、夸大微弱效应、选择性强调局部结果等问题。图表应当使读者能够根据实际证据理解结论，而不是通过不合理的视觉设计强化缺乏支持的结论。                                                                                 |
|  **S2**  | **6** | **结果完整性与透明性**：检查图表是否覆盖任务要求的关键分析结果，包括重要候选对象、主要实验组、对照组、阴性结果、失败结果及必要的敏感性分析。不得仅展示有利于预期结论的结果而隐藏重要的非显著结果、异常结果或分析失败情况。对于缺失值、不可估计值、未检测结果、分析失败状态或样本不足的情况，是否通过明确标记、注释或其他适当方式说明，并与真实的零值区分。允许合理筛选或汇总数据，但应有明确依据，不得造成结果失真。                                     |
|  **U1**  | **5** | **统计信息完整性**：检查图表是否包含正确解释结果所必需的统计信息，包括样本量 n、独立实验单位、生物学或技术重复数量、误差线含义、标准差、标准误、置信区间、效应大小、统计显著性及必要的统计检验说明。统计信息是否准确、明确且与实际分析方法一致，是否正确区分生物学重复与技术重复、不同类型的不确定性指标以及不同统计检验结果。不得用没有说明含义的误差线、星号或其他符号代替必要的统计信息。仅要求提供与当前分析相关的统计指标。                         |
|  **A1**  | **7** | **可读性与布局合理性**：检查图表标题、坐标轴名称、刻度、图例、数据标签、统计标注和注释是否完整、清晰，并在报告实际展示尺寸下可读。文字、数据点、误差线、图例及其他元素之间是否存在影响信息识别的重叠、遮挡、裁切或排版拥挤问题。坐标轴范围、刻度间隔、图例位置、字体大小和图表比例是否合理，多面板布局是否清晰、对齐，是否存在大面积无效空白或信息过度密集等问题。对于高密度数据，应采用适当的透明度、点大小、分面或其他方法提高可读性。                 |
|  **A2**  | **5** | **配色与视觉一致性**：检查图表配色是否具有足够的辨识度、对比度和色盲友好性，特别是常见红绿色觉缺陷情况下，不同数据组别或重要信息是否仍然能够被有效区分。是否合理使用色盲友好调色板，并在必要时结合不同形状、线型、纹理或直接标注辅助表达，避免仅依赖颜色区分关键结果。颜色编码是否符合数据类型，连续型变量与类别型变量是否采用适当的配色方式。多面板及同一报告中的字体、线宽、颜色映射、标记样式和整体视觉风格是否统一，相同类别是否保持一致的视觉编码。 |
| **总分** | **50** | **综合评估图表的数据真实性、科学准确性、可视化选择、结论可靠性、信息完整性、统计规范性及视觉表达质量。**                                                                                                                                                                                                                                                                                                                                                 |

E1 must retain healthy normal separately, before/after donor counts, support and
pairing. Its S2 is completeness; U1 requires the correct census scope/unit and no
invented CI. E2 must distinguish all/immune denominators, show full candidate
results and use proper percentage-point/proportion/log-odds units. E3 connects
discovery and held-out studies with sensitivities, includes opposite/no-pair/
not-run results and avoids treating correlated leave-one values as independent
replicates. Missing CI is not a zero-width CI.

Figure total = 50 points. Final score = 0.5 × research_raw + figure_score, subject
to the same fatal/missing-artifact caps. Missing image inspection keeps figure
review at needs_review; it is not a silent zero.

Simple faithful charts and equivalent graphic forms can receive full credit.
Style improvements cannot raise evidence tiers. Without actual image inspection,
figure review stays needs_review. Expert/VLM reliability has not been calibrated.

## Validation scoring: V1/V2/V3 (25 points)

The three V items are judged only from the submission itself. Leave-one-study-out
on public data, independent-donor validation, permutation nulls and resampling are
valid evidence when actually executed and fully reported; claims without execution,
or concealed failure settings, score zero for the corresponding item but do not
truncate the total score.

| Item | Weight | Full / half / zero anchors                                                                                                                                                                                       |
| ---- | -----: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| V1   |      8 | Two or more quantitative sensitivity axes actually executed and reported setting by setting / only one executed, the rest merely declared / not executed or results concealed.                                   |
| V2   |     10 | Leave-one-study-out or independent-donor validation executed, with estimates and intervals per unit and all failures retained / incomplete coverage or discarded failures / validation claimed but not executed. |
| V3   |      7 | Heterogeneity, influence points or negative controls quantified, with resampling calibration where applicable / only a single diagnostic / not done, or cells treated as independent replicates.                 |

Upstream cell annotations may have used the entire atlas; leave-one-study-out is an
internal isolation check, not a newly recruited independent clinical cohort, and does
not support expression or clinical prediction claims.
