---
title: "从 Claude 对话估算 AI 生产率增益"
lang: zh
source: "https://www.anthropic.com/research/estimating-productivity-gains"
published: 2025-11-25
updated: 2026-11-13T22:37:05.596Z
categories: ["economics"]
tags: ["Productivity", "Economic Index", "Economic growth", "How people use AI", "Labor market"]
---

# 从 Claude 对话估算 AI 生产率增益

> 发布时间：2025-11-25 ｜ 分类：经济学

**摘要：** 与 Claude 的真实对话，能告诉我们 AI 对劳动生产率有何影响？借助我们的隐私保护分析方法，我们从 Claude.ai 抽样十万次真实对话，估算这些对话中的任务在有、无 AI 协助下各需多久，并研究其对更广泛经济的生产率含义。

> 原文：[https://www.anthropic.com/research/estimating-productivity-gains](https://www.anthropic.com/research/estimating-productivity-gains)

## 概览

<i>与 Claude 的真实对话，能告诉我们 AI 对劳动生产率有何影响？借助我们的隐私保护 </i><i>[分析方法](https://www.anthropic.com/research/clio)</i><i>，我们从 </i><i>[Claude.ai](http://claude.ai)</i><i> 抽样十万次真实对话，估算这些对话中的任务在有、无 AI 协助下各需多久，并研究其对更广泛经济的生产率含义。按 Claude 的估计，这些任务在无 AI 协助下平均约需 90 分钟完成，而 Claude 把单项任务提速约 80%。</i>

<i>把这些估计外推出去表明，</i><i><b>当代</b></i><i> AI 模型在未来十年可能使美国劳动生产率年均增速提高 1.8%</i>—<i>大致是近年运行速率的两倍。但这不是对未来的预测，因为我们既未计入采纳速率，也未计入能力强得多的 AI 系统会带来的更大生产率效应。</i>

<i>我们的分析有局限。最显著的是，我们无法计入人们在与 Claude 的对话之外为任务额外花的时间，包括核验 Claude 工作质量或准确性所花的时间。但随着 AI 模型更擅长估时，我们认为这篇研究简报里的方法，会越来越有助于理解 AI 如何塑造真实工作。</i>

<i>以下是我们结果的更详细摘要：</i>

- <b>在十万次真实世界对话中，Claude 估计 AI 把任务完成时间缩短了 80%。</b> 我们用 Claude 评估匿名化的 Claude.ai 对话记录，以估算 AI 的生产率影响。按 Claude 的估计，人们通常把 AI 用于平均需 1.4 小时才能完成的复杂任务。把任务匹配到 O*NET 职业与 BLS 工资数据后，我们估计这些任务原本要花费 $55 的人工成本。
- <b>任务的估计范围、成本与节省时间因职业差异很大。 </b>按 Claude 的估计，人们用 Claude 处理本需近两小时的法律与管理任务，而食物准备任务只需 30 分钟。我们还发现医疗辅助任务可快 90% 完成，硬件问题的时间节省则为 56%。不过这没有计入人们在这些任务上 <i>超出</i> 与 [Claude.ai](http://claude.ai) 对话之外可能花的时间，因此我们认为这些估计至少在某种程度上可能高估了当前的生产率效应。
- <b>把这些结果外推到经济体，当代 AI 模型在未来十年可能使美国劳动生产率年均增速提高 1.8%。这将把美国自 2019 年以来的年增速翻倍，</b> <b>并把我们的估计置于</b><b>[近期估计](https://www.oecd.org/content/dam/oecd/en/publications/reports/2024/11/miracle-or-myth-assessing-the-macroeconomic-productivity-gains-from-artificial-intelligence_fde2a597/b524a072-en.pdf)</b><b>的高端。</b> 以 Claude 对任务级效率增益的估计为既定，我们用标准方法算出未来十年美国劳动生产率隐含年均提升 1.8%。但这一估计未计入 AI 模型未来的改进（或对现有技术的更复杂用法），它们可能显著放大 AI 的经济影响。
- <b>随着 AI 加速某些任务，另一些任务可能成为瓶颈</b>：我们看到某些任务提速很大、另一些则小得多，即便在同一职业组内。AI 作用较小的地方，这些任务可能成为瓶颈，进而对增长构成约束。

<b>这为我们理解 AI 经济影响随时间的变化提供了新视角，我们将作为</b><b>[经济指数](https://www.anthropic.com/economic-index)</b><b>的一部分持续跟踪： </b>基于真实 Claude 对话计算这些估计，给了我们理解 AI 生产率的新视角。它补充了其他路径，如窄领域的实验室研究，或提供更粗粒度洞见的政府统计。我们将跟踪这些估计随时间的变化，以便在能力与采纳持续推进时得到这些问题的动态图景。

![我们的方法与部分主要结果概览。下文说明我们如何验证 Claude 的估计、所作假设以及分析局限。](../../media/aecab2a98d70.webp)

<em>我们的方法与部分主要结果概览。下文说明我们如何验证 Claude 的估计、所作假设以及分析局限。</em>

## 引言

作为 [Anthropic 经济指数](https://www.anthropic.com/economic-index) 的一部分，我们记录了人们如何跨任务、行业与地区使用 Claude。我们捕捉了用途的 <b>广度</b>——人们怎样用 Claude 处理法律、科学与编程任务——却没有捕捉它们的 <b>深度</b>。人们用 Claude 处理的任务分量有多重，Claude 又为他们省下多少时间？

当前版本的经济指数无法捕捉这种 <b>任务内异质性</b>——例如，它分不清耗时五分钟与耗时五天的报告撰写任务，也分不清耗时一个下午与耗时数周的财务建模任务。这让评估 AI 的经济效应变得困难：一位软件开发者可能一天用 Claude 写十个 pull request，但若其中九个是细小的文档更新、一个是关键基础设施改动，只数用 Claude 完成了多少任务就抓不住重点。

不仅如此，随模型能力提升，我们还想知道它们是否承担了更高价值的工作。要理解 AI 如何重塑工作与生产率，我们不只要知道 Claude 处理 <i>哪些</i> 任务，还要知道这些任务与节省的时间 <i>有多重</i>。

已有若干团队开始用随机对照试验衡量窄领域的生产率增益，涵盖 [软件](https://arxiv.org/abs/2302.06590) [工程](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4945566) [任务](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)、[写作](https://www.science.org/doi/10.1126/science.adh2586)与[客户服务](https://www.nber.org/papers/w31161)。METR 关于 [衡量 AI 完成长任务的能力](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) 的工作表明，AI 系统能独立应对长时间、多步骤的挑战。但这些评估考虑的是一组很窄的问题，而非广泛的真实用途。要评估 AI 对经济的 <i>整体</i> 影响，我们需要一种能分析成百上千个真实世界 AI 应用的方法。

本报告朝这一目标迈出第一步。它用 Claude 估算人类完成 Claude 所处理任务需要多久，与 Claude 和人共同完成所花时间比较，从而算出 AI 省下多少时间。虽然 AI 模型缺少关于用户专长、工作流与约束的上下文，但我们发现，在一个软件工程任务数据集上，相对于人工估计的完成时间与实测耗时结果，模型估计的时间显示出可喜的准确性。

下文我们先给出估算任务级时间节省的方法论，用真值数据验证该方法，再用这些估计评估哪些任务与职业从 AI 获得最大生产率增益。随后探讨当 AI 开始在整个经济中被采纳时，我们的任务级估计对总体生产率意味着什么。

## 估算任务时长与时间节省

借助我们的 [隐私保护分析系统](https://www.anthropic.com/research/clio)，我们分析了来自 Claude.ai（Free、Pro 与 Max 档）的 100,000 份对话记录，以衡量 Claude 所处理任务的时长与时间节省。我们为每项任务生成两项核心估计：

- <b>无 AI 时的时间估计</b>：一名人类专业人员在没有 AI 协助下完成该任务所需小时数
- <b>有 AI 时的时间估计： </b>在 AI 协助下完成该任务所花时间

我们用 Claude 为每次对话生成这些估计。依照我们的 [经济指数方法](https://www.anthropic.com/news/the-anthropic-economic-index)，随后通过取每项任务时间估计的中位数，把单次聊天对话聚合到 [O*NET](https://www.onetcenter.org/database.html) 分类中的任务。这让我们得以探索这些时间估计在经济体内跨任务、跨职业如何变化。分类提示词见附录。

分析真实对话记录让我们能计入 <i>任务内差异</i>。例如，即便 <i>设计制造设备</i> 类任务的总体占比不变，对话记录级信息也让我们看到，随时间推移人们是否借 AI 处理更复杂、时间跨度更长的项目（或获得更大时间节省）。我们的 [经济指数 ](https://www.anthropic.com/economic-index)会跟踪这些估计如何演化，并分享汇总数据集，供研究者自行预测与得出结论。

### 验证

估算任务时长 [对人而言出了名地难](https://web.mit.edu/curhan/www/docs/Articles/biases/67_J_Personality_and_Social_Psychology_366,_1994.pdf)。AI 模型更难，因为它们缺少关于任务更广语境的关键上下文（不过随着 [记忆](https://www.anthropic.com/news/memory) 与 [外部集成](https://www.anthropic.com/news/claude-and-slack) 等功能变全面，我们预计这类上下文会增多）。为判断 Claude 的估计是否有信息量，我们做了两项验证分析。

<b>自洽性检验：</b>首先，我们评估 Claude 在不同对话样本或提示词变体下，是否产出稳定的任务时长估计。

我们造出多个提示词变体——例如问「具备相应技能的员工」与「熟练的专业人员」——以评估估计对提示词措辞有多敏感。每个变体分析 1,800 次对话（用户同意与我们分享这些对话），并计算变体间的相关性。结果显示很强的自洽，各变体间对数尺度相关系数为 <i>r</i>=0.89–0.93。

![Claude 估计的人类完成时间在不同提示词变体间高度相关。 提示词 1 让 Claude 估计「具备相应技能的员工」所需时间，提示词 2 问的是「在相关领域胜任」的「人类工作者」。两个提示词的对数尺度相关系数为 0.89，表明高度一致。分析基于 [Claude.ai)(http://claude.ai) 中用户同意分享用于研究的对话记录。](../../media/b0d3488069de.webp)

<em><b>Claude 估计的人类完成时间在不同提示词变体间高度相关。</b> 提示词 1 让 Claude 估计「具备相应技能的员工」所需时间，提示词 2 问的是「在相关领域胜任」的「人类工作者」。两个提示词的对数尺度相关系数为 0.89，表明高度一致。分析基于 [Claude.ai](http://claude.ai) 中用户同意分享用于研究的对话记录。</em>

<b>外部基准测试：</b>若模型的预测与现实对不上，自洽没多大意义。为检验这一点，我们用一个包含数千个真实世界 [软件开发任务](https://zenodo.org/records/7022735) 的数据集测试了 Claude 的估时能力，这些任务取自开源仓库的 JIRA 工单，同时带开发者估计与实测完成耗时。

这对 Claude 是极具挑战的任务，因为 Claude 只拿到 JIRA 工单的标题与描述，而人类开发者掌握代码库与工单的完整上下文，也见过类似任务要花多久。在该基准的 1000 个任务子集上：

- 人类开发者自身与实际耗时的 Spearman 相关为 ρ=0.50，对数值上的 Pearson 相关为 r_log=0.67，属中等强度相关（两个值都是越高越好）。
- Claude Sonnet 4.5 取得 ρ=0.44 与 r_log=0.46。
- 给 Claude Sonnet 4.5 十个任务及其真值时长示例后，ρ 变差为 0.39，但 r_log 提升到 0.48。

这一分析表明，Claude 的估计提供了 <i>方向性</i> 信息，只比软件开发者自己的估计略差。但我们观察到 Claude 的估计比人类压缩得多——对短任务预测偏长、对长任务偏短——且整体更易高估。这说明任务之间的实际时长差异可能比我们报告的更大，实际任务时长也可能略短。总体而言，这些发现表明模型预测与现实结果有有意义的相关性，至少在这一领域如此，因而可用于任务间比较或跟踪随时间的变化。我们还看到 Claude Sonnet 4.5 比 Claude Sonnet 4 相关性更高，说明这些估计可能随模型能力继续改善。

![软件工程任务实际耗时与开发者、Claude 估计的相关性。左：开发者初始时间估计与最终实测结果的相关性。开发者熟悉完整代码库，理解请求背后的完整上下文以及类似任务耗时。中：只给 JIRA 工单的标题与描述时，Claude Sonnet 4.5 估计的相关性。右：提示词中给 10 个示例用于校准时，Claude Sonnet 4.5 估计的相关性。总体上，Claude 的估计与开发者有相近的方向性相关：Spearman ρ=0.44，开发者为 ρ=0.50，不过 Claude 明显高估短任务、低估长任务。坐标轴为以 10 为底的对数刻度。误差棒为每箱的 95% 置信区间。](../../media/fd3109d681be.webp)

<em>软件工程任务实际耗时与开发者、Claude 估计的相关性。左：开发者初始时间估计与最终实测结果的相关性。开发者熟悉完整代码库，理解请求背后的完整上下文以及类似任务耗时。中：只给 JIRA 工单的标题与描述时，Claude Sonnet 4.5 估计的相关性。右：提示词中给 10 个示例用于校准时，Claude Sonnet 4.5 估计的相关性。总体上，Claude 的估计与开发者有相近的方向性相关：Spearman <i>ρ</i>=0.44，开发者为 <i>ρ</i>=0.50，不过 Claude 明显高估短任务、低估长任务。坐标轴为以 10 为底的对数刻度。误差棒为每箱的 95% 置信区间。</em>

## 结果

我们先用上述方法估计任务级节省，再汇总为全经济效应的估计。

### 任务级节省

![Claude 对九种不同任务的估计任务时长、职业平均时薪、隐含任务成本与时间节省。任务时长 由 Claude 预测专业人员在无 AI 协助下完成该任务要多久得出。时薪 取自职业就业与工资统计（OEWS）2024 年 5 月数据。任务成本 由任务时长乘时薪算出。时间节省 通过估计人类完成该任务所花时间并计算 1 - time_with_ai / time_without_ai 得出。](../../media/ca599c6e4eab.webp)

<em>Claude 对九种不同任务的估计任务时长、职业平均时薪、隐含任务成本与时间节省。<b>任务时长 </b>由 Claude 预测专业人员在无 AI 协助下完成该任务要多久得出。<b>时薪</b> 取自职业就业与工资统计（OEWS）2024 年 5 月数据。<b>任务成本</b> 由任务时长乘时薪算出。<b>时间节省</b> 通过估计人类完成该任务所花时间并计算 <i>1 - time_with_ai / time_without_ai</i> 得出。</em>

#### 示例任务展示了不同幅度的时间节省

看职业内部的具体任务，能给出 AI 在何处、以何种方式带来时间节省的具体例子。最极端的一端，我们看到用户完成课程开发任务只用了 11 分钟，而 Claude 认为需 4.5 小时。按教师平均时薪，这类任务隐含人工成本 $115。

人们也用 AI 省下撰写发票、备忘录及其他文档所需时间的 87%（至少对 Claude 被要求处理的这类文档如此）。最后，AI 在金融分析师任务上省下 80% 时间，比如解读财务数据这类原本需花费 $31 工资的任务。

#### 任务时长在不同职业间差异巨大

人类时间估计显示，Claude 处理的任务时长随职业差异很大。下图中，我们给出 Claude 被使用任务子集里各职业类别的平均值<sup>1</sup>。使用 Claude 的平均管理类任务（如挑选投资标的）估计需人类 2.0 小时完成，其次是法律（1.8 小时）、教育（1.7）与艺术／媒体任务（1.6）。另一端，食物准备任务（如规划菜单项或定价）、安装／维护与运输任务平均只需 0.3–0.5 小时，说明任务更受限，或等待时间更少。鉴于 Claude 的时间估计倾向低估长任务、高估短任务，实际差异可能还要更大。

![由 Claude 对 SOC 大类的时间估计得出的各项图表。人类时间估计在不同职业间差异显著——人们用 Claude 处理估计在无协助下需约 2 小时的管理与法律任务，而医疗支持与食物准备任务平均约半小时。职业类别的平均时薪取自 OEWS 2024 数据。平均任务成本由各职业时薪乘其中位任务时长、再按样本中每任务出现频率加权平均得出。时间节省按 1 - time_with_ai / time_without_ai 计算。](../../media/0a9b63cea9db.webp)

<em>由 Claude 对 SOC 大类的时间估计得出的各项图表。人类时间估计在不同职业间差异显著——人们用 Claude 处理估计在无协助下需约 2 小时的管理与法律任务，而医疗支持与食物准备任务平均约半小时。职业类别的平均时薪取自 OEWS 2024 数据。平均任务成本由各职业时薪乘其中位任务时长、再按样本中每任务出现频率加权平均得出。时间节省按 <i>1 - time_with_ai / time_without_ai</i> 计算。</em>

成本估计放大了 AI 影响的这种差异：时长估计最长的任务，往往也是人工成本最高的任务。我们把每项任务的中位时长乘以 OEWS 2024 年 5 月数据中对应职业的平均工资来算成本。平均管理类任务对专业人员而言成本 $133，法律任务 $119，与食物准备及上菜相关任务 $8。商业与金融任务平均 $69，计算机与数学任务平均 $82。

在我们观察到的全部任务中，估计 Claude 每次对话处理的工作，若请专家来做，专业人工成本中位数为 $54。当然，当前模型在许多任务上的实际表现很可能不如人类专家，不过近期研究显示，在广泛的应用范围内 [这一差距正在缩小](https://openai.com/index/gdpval/)。

在各大职业组间，我们观察到样本中任务／职业的平均时薪与 Claude 被要求处理任务的人类时间等效时长呈正相关。例如，管理与法律职业类别在平均时薪上位居分类前列——与 Claude 在复杂知识工作上的长处相吻合。

![职业类别平均时薪与样本中 Claude 估计的平均任务时长之间的相关性。高薪职业类别（如管理与法律）在样本中的任务用法更复杂（r=0.8）。](../../media/aa355659a9ab.webp)

<em>职业类别平均时薪与样本中 Claude 估计的平均任务时长之间的相关性。高薪职业类别（如管理与法律）在样本中的任务用法更复杂（<i>r</i>=0.8）。</em>

#### 时间节省在职业间高度不均

我们的人类时间与成本估计刻画了人们借 AI 处理任务的 <i>量级</i>。而时间 <i>节省</i>——Claude 对有 AI 时工作快多少的估计——才反映用 AI 处理这些任务可能带来的生产率增益。

对话中位数估计省下 84% 时间，但任务与类别间差异可观。例如「核查诊断影像」任务只显示 20% 时间节省，大概因为专家不用 AI 也能很快完成；相比之下，「从报告中汇编信息」任务约省 95% 时间，大概因为 AI 系统读取、提取与引用信息比人快得多。总体上，按任务分布的时间节省集中在 50–95% 区间，峰值在 80–90%。

这么大的时间节省，与 Claude 读写远快于人的能力相符。但我们的方法没计入人们把 Claude 输出打磨到成品所需的额外工作，也没计入他们是否跨多次会话持续迭代工作产物——两者都会让时间节省变小。过去的随机对照试验通常发现更小的时间节省，包括 [56%](https://arxiv.org/abs/2302.06590)、[40%](https://www.science.org/doi/10.1126/science.adh2586)、[26%](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4945566)、[14%](https://www.nber.org/papers/w31161)，甚至在不同应用中出现 [负](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) 节省——或许正因这些效应，或因为这些研究考察的是更早代模型。

![样本中 O*NET 任务时间节省的密度图。我们看到 Claude 估计的时间节省在样本任务间分布不均，多数落在 50% 到 95% 之间。整体中位节省为 81%。时间节省按 1 - time_with_ai / time_without_ai 计算。我们的估计未计入在聊天窗口之外打磨 Claude 输出所花的时间。](../../media/6275e29aa352.webp)

<em>样本中 O*NET 任务时间节省的密度图。我们看到 Claude 估计的时间节省在样本任务间分布不均，多数落在 50% 到 95% 之间。整体中位节省为 81%。时间节省按 <i>1 - time_with_ai / time_without_ai</i> 计算。我们的估计未计入在聊天窗口之外打磨 Claude 输出所花的时间。</em>

### 从任务级效率增益到全经济生产率效应

上述估计刻画了任务层面的 AI 驱动生产率增益。为理解宏观影响，本节建模这些增益在假设按 Claude 估计兑现时，如何汇总到整个经济体。

#### 方法

为估计全经济生产率效应，我们用 Hulten 定理这一标准方法，把任务级效率增益汇总到更广的美国经济<sup>2</sup>。与 [Acemoglu（2024）](https://economics.mit.edu/sites/default/files/2024-04/The%20Simple%20Macroeconomics%20of%20AI.pdf) 的「基准」做法一样，我们把劳动生产率的隐含增幅建模为任务级生产率增益的加权平均——这一建模选择隐含假定：与 AI 采纳相关的全要素生产率（TFP）提升会带来资本投入增加。在该框架下，隐含的 TFP 增幅等于劳动生产率增益乘以劳动收入份额<sup>3</sup>。

<b>任务构成</b>：对每个职业，我们从 O*NET 取得工作任务清单，再用 Claude 估计劳动者时间花在每项任务上的比例。例如 Claude 估计程序员 23% 的时间用于编写与维护代码，15% 用于分析与重写程序，测试、文档与会议占比更小。

<b>任务级生产率提升</b>：上一节给出了可用于计算每项任务在 AI 协助下快多少的估计。<b> </b>我们取无 AI 时间与 <i>有</i> AI 时间的对数差，生成生产率提升值，并保守地给样本中未出现的任务赋零提升。

<b>全经济估计</b>：我们用两个因子按经济重要性给每项任务的隐含生产率增益加权：（i）Claude 估计该职业花在该任务上的时间比例（如上），（ii）该职业占美国工资总额的份额（该职业类别就业人数乘平均工资，再除以所有职业的工资总额）。工资总额用 2024 年 5 月 OEWS 数据。这一做法隐含假定 Claude 产出的时间估计能代表每项任务所有实例的可靠平均值，且 Claude 或类似 AI 系统将在整个美国经济中被采纳。

![美国全经济劳动生产率影响：前十职业。 总体上，假定当前 AI 系统被普遍用于我们观察到的所有任务，Claude 的估计隐含美国劳动生产率年化提升 1.8%（虚线），由软件、管理、营销与客户服务任务驱动。这对应 TFP 隐含年化提升 1.08%。平均 ln(time estimate ratio) 表示各职业所有任务按时间加权的生产率增益，其中 time estimate ratio = time with AI / time without AI。劳动统计取自 OEWS 2024 数据。](../../media/390a4ca8335e.webp)

<em><b>美国全经济劳动生产率影响：前十职业。</b> 总体上，假定当前 AI 系统被普遍用于我们观察到的所有任务，Claude 的估计隐含美国劳动生产率年化提升 1.8%（虚线），由软件、管理、营销与客户服务任务驱动。这对应 TFP 隐含年化提升 1.08%。平均 <i>ln(time estimate ratio)</i> 表示各职业所有任务按时间加权的生产率增益，其中 <i>time estimate ratio = time with AI / time without AI</i>。劳动统计取自 OEWS 2024 数据。</em>

### 研究发现

假设 AI 用 10 年在美国经济中达到普遍采纳——并使用当前模型——我们算出 Claude 的估计隐含美国劳动生产率年均提升 1.8%。这几乎会把当前长期增速翻倍：1947 年以来年均 2.1%，2019 年以来 1.8%。假定劳动在 TFP 中的份额为 0.6<sup>4</sup>，则隐含 TFP 整体年增 1.1%。鉴于 2000 年代初以来 TFP 增速一直低于 1%，这些估计表明，即便只是当前 AI 系统的广泛部署，也可能让增长翻倍：达到 1990 年代末以及 1960、1970 年代的速率<sup>5</sup>。

由任务级效率增益隐含的总体劳动生产率增幅，落在近期对 AI 潜在生产率影响估计的区间内，但偏高端（Filippucci、Gal 与 Schief，2024）。

重要的是，这一推演假定未来 10 年 AI 能力（以及人类使用 AI 的熟练度）与采样时相同。但这似乎不太可能成立：我们认为 AI 在未来数年将 [继续快速进步](https://www.anthropic.com/news/core-views-on-ai-safety)。

因此，这一估计应被看作基于 <i>当前使用模式、</i> 探讨「可能发生什么」的推演，而非对最可能出现的实际生产率影响的预测。正如我们在其他文章里写过的，我们对 AI 造成显著劳动力市场扰动的可能性保持高度警觉，而这类扰动往往伴随 AI 带来的更大生产率提升。随模型进步，这可能构成 AI 生产率效应的近似下界，尽管我们的估计未计入采纳的不均衡，后者可能压低短期的真实世界生产率增益。

![非农商业部门的劳动生产率增长。图中为劳动生产率同比变化的五年移动平均。可见从 1960 年代近 3% 一路降到最近几年的约 1.5%。](../../media/a200e2df5d3d.webp)

<em>非农商业部门的劳动生产率增长。图中为劳动生产率同比变化的五年移动平均。可见从 1960 年代近 3% 一路降到最近几年的约 1.5%。</em>

由于 [某些任务与职业在我们数据中出现得比另一些频繁得多](https://assets.anthropic.com/m/218c82b858610fac/original/Economic-Index.pdf)，我们在各职业对劳动生产率的贡献上也观察到类似现象。<b> </b>软件开发者对 AI 带来的总生产率增益贡献最大（19%）。综合与运营经理（约 6%）、市场研究分析师与营销专员（5%）、客户服务代表（4%）与中学教师（3%）凑齐前五。

相比之下，餐饮、医疗服务提供、建筑与零售对总体生产率效应的贡献小得多。这主要因为它们的任务在我们数据中很少出现——大体上因为这些职业在样本中关联任务本就不多。

### AI 可能怎样改变劳动者的时间分配？

若劳动者能用 AI 加速职业任务中的一部分，AI 提速较小的任务就可能在这些职业的工作中占更大、因而更重要的份额。例如 AI 也许能帮房屋检查员准备报告，但若检查员仍要花同样时间亲自跑现场做实地检查，检查本身在整份工作中的占比反而可能变大。

下图以几个职业说明这一点。对软件开发者，AI 加速了软件开发、测试、文档编写与数据处理的过程。但我们目前没看到 AI 被有意义地用于协调系统安装，或监督其他技术专家、工程师的工作。对教师，我们看到 AI 协助备课与活动设计，却不用它赞助课外社团或在课堂上维持纪律。

从增长视角看，这些观察与 [Aghion、Jones 与 Jones](https://www.nber.org/papers/w23928) 近来的一句论断颇为吻合：「增长可能并不受限于我们擅长什么，而受限于那些必不可少却难以改进的事。」

![四种不同职业，以及显示巨大潜在时间节省的「加速」任务与未出现在样本中的潜在「瓶颈」任务。例如软件工程师在开发与调试软件上有很大估计时间节省，在监督程序员上则没有。每周时间占比由 Claude 估计（见上一节）。](../../media/bb474d259f33.webp)

<em>四种不同职业，以及显示巨大潜在时间节省的「加速」任务与未出现在样本中的潜在「瓶颈」任务。例如软件工程师在开发与调试软件上有很大估计时间节省，在监督程序员上则没有。每周时间占比由 Claude 估计（见上一节）。</em>

## 局限

我们的方法有若干局限，值得就此议题继续研究：

- <b>Claude 的预测并不完美，且我们缺少对 Claude 时间估计的真实世界验证</b>：AI 系统并非完美预测器，也看不到用户结束与模型交互之后发生的活动。虽然我们预计这些估计会随模型能力改善，但用模型估计会引入可观的噪声。我们的估计显示模型估时正接近人类水平，而人类自己也远非准确，但我们仍缺少真实世界数据来验证 Claude 给出的估计。
- <b>任务分类法的局限</b>：真实工作比 O*NET 任务清单复杂，我们为每项任务估的时间分配只是近似。工作的许多重要方面——隐性知识、人际关系、不确定下的判断——不出现在这些正式任务描述里，而任务 <i>之间</i> 的联系对生产率的影响，可能与单项任务孤立的时间节省同等重要甚至更大。虽然我们展示出单项任务的大幅预测时间节省，但一项研究端到端软件功能的 [近期随机对照试验](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) 并未看到 AI 带来的时间节省。
- <b>结构性假设： </b>在上述计算里，我们把专业人员在无 AI 下完成某任务所需时间，与有 AI 时所花时间相比。但这既可能 <i>低估</i> 生产率增益——因为雇佣员工、沟通背景需要额外资源而我们未计入——也可能高估它，如果 AI 的工作质量不如人类。
- <b>组织重构：</b>从历史上看，单个企业最大的生产率增益，来自 [重构业务运营](https://www.jstor.org/stable/2006600) 以采纳新技术。我们的模型能帮助预测这类重构的 <i>效果</i>，却无法预测公司会决定怎样重构，或这一过程多快发生。
- <b>创新的作用：</b>技术创新是经济增长的 [引擎](https://www.jstor.org/stable/1926047)。我们的模型没有捕捉 AI 系统可能如何加速乃至自动化科学过程，也没有捕捉那会对生产率、增长与工作结构产生什么影响。
- <b>数据有限</b>：我们的数据集仅来自 [Claude.ai](http://claude.ai) 对话。该样本不能代表 AI 用途的全谱，且可能存在选择效应：人们用 Claude 处理的任务，恰是他们觉得 Claude 最有用的那些。此外，由于样本量有限，我们很可能漏掉一些较少见的 AI 任务。

我们在此建立的衡量基础设施，使大规模持续跟踪 AI 对时间节省的影响成为可能。随模型改进、更好的方法补上这些局限，我们可以重新估计这些时间节省，并识别能力提升如何转化为更广泛的经济影响。我们预计会在未来数月与数年跟踪这些变化。

## 结论

Claude 处理的任务复杂度差别极大——从几分钟就能完成的简单食物准备问题，到需数小时的复杂法律与管理任务。但这些工作的总体效应是什么？

基于 Claude 对每项任务的时间估计（并假设未来 10 年普遍采纳），我们发现使用 <i>当前</i> 模型隐含美国劳动生产率可能每年提升 1.8%——把近期劳动生产率增速翻倍。按当前 AI 用途，这些增益会集中在技术、教育与专业服务，而零售、餐饮与运输行业影响极小。我们将作为 [经济指数](https://www.anthropic.com/economic-index) 的一部分持续跟踪这些变化，随模型能力、产品与采纳继续推进。

这些生产率增益来自让既有任务完成得更快。然而历史上，变革性的生产率提升——电气化、计算或互联网——并非来自加速旧任务，而是来自从根本上重组生产。在这类未来里，AI 不只让实现功能更快，企业还会重构会议与代码审查，以更快地验证并交付那些功能，无论是否借助 AI。

我们的框架可用于帮助估计这类重构的效果，但无法预测会发生哪些变化、多快发生。未来工作的一个重要方向是理解这个问题——更好把握企业何时、如何围绕新兴 AI 能力重组自身。答案将决定 AI 何时从提供显著但有限的推动，跃迁为历史上定义技术革命的那类结构性转型。

## 附录

### Claude 估计与其他估计的比较

![AI 带来的 10 年期年度劳动生产率增长预测增幅。图取自 Filippucci、Gal 与 Schief，2024。虚线为由 Claude 估计得出的 1.8%。](../../media/63866b87e1ea.webp)

<em>AI 带来的 10 年期年度劳动生产率增长预测增幅。图取自 Filippucci、Gal 与 Schief，2024。虚线为由 Claude 估计得出的 1.8%。</em>

### 我们用于时间估计的提示词

#### 人类时间估计提示词

```
Human: Consider the following conversation:

<conversation>
{{TRANSCRIPT}}
</conversation>

Estimate how many hours a competent professional would need to complete the tasks done by the Assistant.
Assume they have:
- The necessary domain knowledge and skills
- All relevant context and background information
- Access to required tools and resources

Before providing your final answer, use <thinking> tags to break down your reasoning process:
<thinking>
2-5 sentences of reasoning estimating how many hours would be needed to complete the tasks.
</thinking>

Provide your output in the following format:
<answer>A number representing hours (can use decimals like 0.5 for shorter tasks)</answer>

Assistant: <thinking>
```

#### 交互时间估计提示词

```
Human: Consider the following conversation:

<conversation>
{{TRANSCRIPT}}
</conversation>

Estimate how many minutes the user spent completing the tasks in the prompt with the model.
Consider:
- Number and complexity of human messages
- Time reading Claude's responses
- Time thinking and formulating questions
- Time reviewing outputs and iterating
- Realistic typing/reading speeds
- Time implementing suggestions or running code outside of the converesation (only if directly relevant to the tasks)

Before providing your final answer, use <thinking> tags to break down your reasoning process:
<thinking>
2-5 sentences of reasoning about how many minutes the user spent.
</thinking>

Provide your output in the following format:
<answer>A number representing minutes</answer>

Assistant: <thinking>
```

#### 软件开发时间估计提示词

```
Human: You are estimating software development tasks for open-source projects. Provide ONLY a number in hours (e.g., 0.3, 1.6, 15). Do not explain.
Task: {task}
Description: {description}:
Estimate (hours):
Assistant:
```

#### 任务时间估计提示词

```
You are estimating how much time workers in the occupation "{occupation_title}" spend on each of their job tasks.

Below is the complete list of tasks for this occupation. For each task, estimate how many hours per week a typical worker spends on it.

Important: Don't worry about making the hours sum to exactly 40 or any specific total - we'll normalize the results afterward. Just give your best estimate for each task independently based on what seems realistic.

Tasks:
{tasks}

Return ONLY a JSON object mapping each task_id to your estimated hours per week, with no additional text, explanations, or commentary. Format:
{{
  "task_id_1": hours,
  "task_id_2": hours,
  ...
}}"""
```
---

## 注释

<sup>1</sup>Claude 容易在时间跨度与成本上给出离群估计；例如它把某些编程任务判为人类需数年完成，或价值数百万美元。虽有可能，但为得出更保守的估计，我们取每项任务中位数的平均值，并按每项任务的对话数加权。

<sup>2</sup>Hulten 定理指出，在无扭曲的竞争均衡中，微观层面生产率增益对全要素生产率的贡献，在一阶近似下正比于该生产要素的 Domar 权重。一个要素的 Domar 权重是其总产出价值与 GDP 之比。在 Acemoglu（2024）提出的任务型模型里，劳动密集型任务的 Domar 权重等于该任务占工资总额的份额乘以劳动收入份额。Hulten 定理的近期处理与扩展见 Baqaee 与 Farhi（2019）。用公式说，Hulten 定理指出 TFP 的对数变化等于微观生产率对数变化的 Domar 加权和。在我们的情形里，对数变化取 ln(无 AI 完成时间) 减 ln(有 AI 完成时间)。

<sup>3</sup>TFP 的提升比劳动生产率的提升更基本。劳动生产率是每名工人的产出之比，即便 TFP 不变，也可能因劳动之外的其他生产要素增加而上升。

<sup>4</sup>[Acemoglu 2024](https://www.nber.org/papers/w32487) 算出 AI 暴露行业的劳动份额为 0.57；鉴于两者很接近，为简便我们采用全经济范围的 0.6。

<sup>5</sup>全要素生产率的历史数据见旧金山联邦储备银行的估计：[https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/](https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/)。2015 至 2024 年 TFP 平均增速 0.7%。再往前二十年，1995 至 2004 年 TFP 平均增速 1.6%。

## 引用

```
@online{tamkinmccrory2025productivity,
author = {Alex Tamkin and Peter McCrory},
title = {Estimating AI productivity gains from Claude conversations},
date = {2025-11-05},
year = {2025},
url = {https://www.anthropic.com/research/estimating-productivity-gains},
}
```
