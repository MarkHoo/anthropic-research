---
title: "AI 对劳动力市场的影响：一种新的度量与早期证据"
lang: zh
source: "https://www.anthropic.com/research/labor-market-impacts"
published: 2026-03-05
updated: 2026-11-13T17:02:43.422Z
categories: ["economics"]
tags: ["Labor market", "Economic Index", "Economic Futures", "How people use AI"]
---

# AI 对劳动力市场的影响：一种新的度量与早期证据

> 发布时间：2026-03-05 ｜ 分类：经济学

**摘要：** 我们提出一个理解 AI 劳动力市场影响的新框架，并用早期数据加以检验。

> 原文：[https://www.anthropic.com/research/labor-market-impacts](https://www.anthropic.com/research/labor-market-impacts)

### 关键发现

- 我们引入一种衡量 AI 替代风险的新指标——<i>观测暴露度</i>，它把 LLM 的理论能力与真实世界的使用数据结合起来，对自动化（而非辅助性）用途、以及与工作相关的用途赋予更高权重
- AI 远未达到其理论能力上限：实际覆盖率仍只是可行范围的一小部分
- 观测暴露度较高的职业，被美国劳工统计局（BLS）预测在 2034 年前增长更慢
- 暴露度最高职业中的从业者，更可能年龄偏大、为女性、受教育程度更高、薪酬更高
- 自 2022 年末以来，我们未发现高暴露度从业者的失业出现系统性上升，但有初步证据显示，高暴露度职业里年轻从业者的招聘有所放缓

## 引言

AI 的快速普及正催生一波衡量与预测其劳动力市场影响的研究。但以往方法的历史表现，让我们有理由保持谦逊。

例如，一项颇具影响的岗位离岸外包可能性研究曾认定约四分之一的美国岗位面临风险，但十年之后，其中大多数岗位仍保持了健康的就业增长。政府自身的职业增长预测虽然方向正确，但相比对历史趋势做线性外推，几乎没有增添多少预测价值。即便事后回看，重大经济冲击对劳动力市场的影响也常常并不清晰。关于工业机器人就业效应的研究得出了彼此相反的结论，而归因于中国贸易冲击的岗位流失规模至今仍有争议。<sup>1</sup>

本文提出一个理解 AI 劳动力市场影响的新框架，并用早期数据加以检验，结果发现迄今 AI 影响就业的证据有限。我们的目标是确立一套衡量 AI 如何影响就业的方法，并周期性重做这些分析。这套方法无法覆盖 AI 重塑劳动力市场的每一条渠道，但趁着实质性影响尚未显现时先把地基打好，我们希望未来的发现能比事后分析更可靠地识别出经济扰动。

AI 的影响也可能一目了然。而本框架在效应含混不清时最为有用——它有助于在岗位替代尚不可见之前，先找出最脆弱的那些工作。

## 反事实

当效应巨大且突然时，因果推断反而容易。新冠疫情及配套政策措施造成的经济扰动极其显著，以至许多问题根本用不上复杂的统计方法。例如，疫情最初几周失业率急剧跳升，几乎没有给其他解释留下余地。

然而 AI 的影响或许不像新冠，更像互联网或对华贸易。其效应可能不会从总体失业数据中立刻显现；贸易政策、商业周期等因素都可能让趋势线的解读变得模糊。

一种常见做法是，比较 AI 暴露度高低不同的从业者、企业或行业之间的结果，以便把 AI 的效应从各种混杂力量中剥离出来。<sup>2</sup>暴露度通常在任务层面定义：例如 AI 能给作业打分却无法管理课堂，因此教师被认为比那些整份工作都可远程完成的从业者暴露度更低。

我们的工作沿用了这种基于任务的思路，纳入理论 AI 能力与实际使用两方面的度量，再汇总到职业层面。<sup>3</sup>

## 衡量暴露度

我们的方法结合了三个来源的数据。

1. [O*NET 数据库](https://www.onetcenter.org/database.html)，它列举了美国约 800 个独立职业所对应的任务。
1. 我们自己（按 [Anthropic 经济指数](https://www.anthropic.com/economic-index) 衡量的）使用数据。
1. Eloundou 等（2023）的任务级暴露度估计，衡量 LLM 在理论上能否让某项任务至少快一倍。

Eloundou 等人的指标 β 用一套简单量表给任务打分：若仅靠 LLM 就能把任务速度翻倍记 1，若需要构建在 LLM 之上的额外工具或软件记 0.5，否则记 0。<sup>4</sup>

实际使用为何会低于理论能力？一些理论上可行的任务可能因模型局限而未出现在使用数据中；另一些则可能因法律约束、特定软件要求、人工核验环节或其他障碍而扩散缓慢。例如，Eloundou 等把「批准处方续配并向药房提供处方信息」标为完全暴露（β=1）。我们并未观察到 Claude 执行该任务，不过这一评估看起来没错：理论上它确实可以被 LLM 加速。

话虽如此，理论能力与实际使用这两种度量高度相关。如图 1 所示，此前四期经济指数报告中所观察到的任务里，97% 落在 Eloundou 等评为理论可行的类别中（β=0.5 或 β=1.0）。

![按 Eloundou 等任务暴露度评级划分的 Claude 使用占比 本图展示 Claude 使用量在按理论 AI 暴露度分组的 O*NET 任务上的分布。评为 β=1（仅靠 LLM 即可完全胜任）的任务占所观测 Claude 使用量的 68%，而评为 β=0（不可行）的任务仅占 3%。Claude 使用数据来自此前四期经济指数报告。](../../media/2abba408a392.webp)

<em>Figure 1：<b>按 Eloundou 等任务暴露度评级划分的 Claude 使用占比
</b>本图展示 Claude 使用量在按理论 AI 暴露度分组的 O*NET 任务上的分布。评为 β=1（仅靠 LLM 即可完全胜任）的任务占所观测 Claude 使用量的 68%，而评为 β=0（不可行）的任务仅占 3%。Claude 使用数据来自此前四期经济指数报告。</em>

### 职业暴露度的新度量

我们的新指标<i>观测暴露度</i>意在量化这样一件事：在 LLM 理论上能够加速的那些任务中，哪些真正在专业场景里出现了自动化使用？理论能力覆盖的任务范围要广得多。通过追踪这一差距如何收窄，观测暴露度能在经济变化发生之时就提供洞察。

我们的指标从质性上刻画了若干我们认为可预测岗位影响的 AI 使用特征。在以下情形下，一份工作的暴露度更高：

- 其任务在理论上可由 AI 完成
- 其任务在 Anthropic 经济指数中出现可观使用<sup>5</sup>
- 其任务发生在与工作相关的情境中
- 自动化使用模式或 API 实现的占比相对较高
- 受 AI 影响的任务在整个岗位中占比较大<sup>6</sup>

数学细节见[附录](https://assets.claude.com/e5f77fc0e77c0185110b5e4b909602791ae76eae.pdf)。对于理论上 LLM 能够胜任的任务，若其在 Claude 流量中出现了足够多的与工作相关的使用，我们就把它计为已覆盖。随后按任务的实际执行方式作调整：完全自动化的实现取满权重，辅助性使用取半权重。最后，以各项任务所占时间比例为权重，把任务级覆盖度平均汇总到职业层面。

图 2 以红色显示观测暴露度，以蓝色显示 Eloundou 等的 β，按宽泛职业类别分组，展示我们平台上理论能力与实际使用之间的差别。计算时先按我们的时间占比度量加权平均到职业层面，再按总就业人数加权平均到职业类别。例如，β 指标显示，计算机与数学（94%）以及办公室与行政（90%）职业中的多数任务都有 LLM 渗透空间。

![按职业类别划分的理论能力与观测暴露度  LLM 理论上可完成的岗位任务占比（蓝色区域），以及我们由使用数据得出的岗位覆盖度度量（红色区域）。](../../media/eb1420103c9a.webp)

<em>Figure 2：<b>按职业类别划分的理论能力与观测暴露度
</b> LLM 理论上可完成的岗位任务占比（蓝色区域），以及我们由使用数据得出的岗位覆盖度度量（红色区域）。</em>

红色区域描绘的是 Anthropic 经济指数所反映的 LLM 使用，展示人们在专业场景中如何使用 Claude。覆盖度表明 AI 远未达到其理论能力。例如，Claude 目前仅覆盖计算机与数学类别全部任务的 33%。

随着能力进步、采用扩散、部署深化，红色区域将逐步扩张直至覆盖蓝色。此外还有一大片未被覆盖的区域；当然，许多任务仍在 AI 能力之外——从修剪果树、操作农机这类农业体力劳动，到出庭代理当事人这类法律工作。

图 3 给出该指标下暴露度最高的十个职业。与其他显示 Claude 被大量用于编程的数据一致，计算机程序员居首，覆盖率 75%；其次是客服代表，其主要任务在我们第一方 API 流量中出现得越来越多；最后是数据录入员，其阅读源文档并录入数据的主任务出现显著自动化，覆盖率 67%。

![暴露度最高的职业  按我们的任务覆盖度度量得出的暴露度最高的十个职业。](../../media/1232a6cb6dc3.webp)

<em>Figure 3：<b>暴露度最高的职业
</b> 按我们的任务覆盖度度量得出的暴露度最高的十个职业。</em>

在另一端，30% 的从业者覆盖度为零，因为其任务在我们数据中出现的频率太低，未达到最低阈值。这一群体包括厨师、摩托车修理工、救生员、调酒师、洗碗工和试衣间服务员等。

## 暴露度与预测岗位增长及从业者特征的关系

美国劳工统计局（BLS）定期发布就业预测，最新一轮发布于 2025 年，涵盖对 2024 至 2034 年各职业就业变化的[预测](https://data.bls.gov/projections/occupationProj)。图 4 中，我们把岗位级覆盖度度量与他们的预测作了对比。

以当前就业人数加权的职业层面回归发现，观测暴露度越高的岗位，其增长预测略弱。覆盖率每上升 10 个百分点，BLS 的增长预测下降 0.6 个百分点。这在某种程度上提供了验证：我们的度量与劳动力市场分析师独立得出的估计方向一致，尽管关系较弱。有趣的是，单用 Eloundou 等的度量并不存在这种相关性。

![BLS 对 2024—2034 年就业增长的预测与观测暴露度  分箱散点图，共 25 个等规模分箱。每个实心点表示一个分箱的平均观测暴露度与预测就业变化。虚线为按当前就业水平加权的简单线性回归拟合线。小菱形标出若干示例职业以便说明。](../../media/2fb7b676d471.webp)

<em>Figure 4：<b>BLS 对 2024—2034 年就业增长的预测与观测暴露度
</b> 分箱散点图，共 25 个等规模分箱。每个实心点表示一个分箱的平均观测暴露度与预测就业变化。虚线为按当前就业水平加权的简单线性回归拟合线。小菱形标出若干示例职业以便说明。</em>

图 5 使用当前人口调查数据，展示 ChatGPT 发布前三个月（2022 年 8 月至 10 月）暴露度最高四分位从业者，与覆盖度为零的 30% 从业者的特征。<sup>7</sup>两组差异很大。暴露度较高组为女性的概率高 16 个百分点，为白人的概率高 11 个百分点，为亚裔的概率接近两倍。他们平均收入高出 47%，受教育程度也更高。例如，拥有研究生学位者在零暴露组占 4.5%，在最高暴露组占 17.4%，相差近四倍。

![高暴露度与低暴露度从业者之间的差异，当前人口调查](../../media/c1db19f54e50.webp)

<em>Figure 5：<b>高暴露度与低暴露度从业者之间的差异，当前人口调查</b></em>

## 优先考察哪些结果

有了这些暴露度度量，接下来的问题是该观察什么。研究者采取了不同路径。例如，Gimbel 等（2025）用当前人口调查追踪职业构成的变化，其论点是：AI 若引发经济的重要重构，必然表现为岗位分布的变化。¹（他们发现迄今变化并不显著。）Brynjolfsson 等（2025）用薪资处理公司 ADP 的数据，按年龄组考察就业水平；Acemoglu 等（2022）与 Hampole 等（2025）则分别使用 Burning Glass（现为 Lightcast）与 Revelio 的招聘帖子数据。

我们把失业作为优先结果指标，因为它最直接地刻画了经济损害的可能性——失业者有工作意愿却尚未找到工作。在这种情况下，招聘帖子与就业量未必意味着需要政策回应：某个高暴露岗位的招聘帖减少，可能被相关岗位的空缺增加所抵消。AI 造成的大多数有害劳动力市场变化，理应都包含一段失业上升期，因为被替代的从业者需要寻找其他出路。当前人口调查很适合追踪这一点，因为失业受访者会报告此前的岗位与行业。

## 初步结果

接下来我们研究失业率的变化趋势，把职业层面的度量与当前人口调查中的受访者对应起来。

解读覆盖度度量时，一个关键问题是：哪些从业者应被视为受到了处理？仅 10% 的任务覆盖率就该预期就业变化吗？Gans 与 Goldfarb（2025）指出，如果 O 型环模型最能描述岗位，那么只有当全部任务都出现某种程度的 AI 渗透时，才可能看到就业效应。Hampole 等（2025）认为平均暴露度会降低劳动力需求，但暴露度<i>集中</i>于少数任务则可能抵消这一效应。Autor 与 Thompson（2025）则强调剩余任务所要求的专业水平。

为求简洁，同时考虑到我们最关心的是大规模影响，我们的分析以「影响应最先体现在平均暴露度最高的群体」这一思路为中心。我们把按时间加权的任务覆盖度处于最高四分位的从业者，与最低四分位者作比较。若 AI 能力快速进步，覆盖度较低百分位的群体也可能有较高任务覆盖率，这时绝对阈值或许更有用。但我们假定影响应先波及暴露度最高的从业者，并给出改变处理组界定阈值后的结果。

图 6 上图显示 2016 年以来暴露度最高四分位从业者与零暴露组的失业率原始趋势。新冠期间，AI 暴露度较低的从业者——他们更可能从事需到场的工作——失业率上升幅度大得多。此后两组趋势大体相近。下图在双重差分框架下度量最高与最低暴露度从业者之间差距的大小，与原始数据的发现一致。ChatGPT 发布以来差距的平均变化很小且不显著，说明暴露度较高组的失业率略有上升，但该效应与零无法区分。<sup>8</sup>

![观测暴露度最高四分位从业者与无 AI 暴露从业者的失业率趋势，当前人口调查  上图显示暴露度最高四分位从业者（红线）与 30% 零暴露从业者的失业率。下图在双重差分框架下度量两条序列之间的差距。](../../media/c746d1d2fe06.webp)

<em>Figure 6：<b>观测暴露度最高四分位从业者与无 AI 暴露从业者的失业率趋势，当前人口调查
</b> 上图显示暴露度最高四分位从业者（红线）与 30% 零暴露从业者的失业率。下图在双重差分框架下度量两条序列之间的差距。</em>

这套框架能识别什么样的情形？按合并估计的置信区间，约 1 个百分点量级的失业率差异性上升是可检出的（这会随新数据到来而变化，因此只是粗略估计）。若最高 10% 群体内的从业者全部被裁，会使最高四分位组内失业率从 3% 升至 43%，并使总体失业率从 4% 升至 13%。

另一种规模较小但仍令人担忧的影响，是所谓「白领版大衰退」之类的情形。2007—2009 年大衰退期间，美国失业率从 5% 翻番至 10%。若暴露度最高四分位组同样翻番，其失业率将从 3% 升至 6%，这在本分析中同样应当可见。注意我们的核心估计基于暴露组相对低暴露组失业率的<i>差异性</i>变化。若所有从业者的失业率同步上升，我们不会把它归因于 AI 进步——毕竟仍有大量任务未受影响。

一个尤其值得关注的群体是年轻从业者。Brynjolfsson 等报告，22 至 25 岁从业者在暴露度较高职业中的就业下降 6—16%。他们把这一下降主要归因于招聘放缓，而非离职增加。<sup>9</sup>

我们发现，暴露度较高职业中年轻从业者的失业率保持平稳（见[附录](https://assets.claude.com/e5f77fc0e77c0185110b5e4b909602791ae76eae.pdf)）。但招聘放缓未必表现为失业上升，因为许多年轻从业者是劳动力市场新进入者，在 CPS 数据中没有登记职业，也可能退出劳动力而非计为失业。为直接考察招聘，我们利用 CPS 的面板维度，统计 22—25 岁从业者中随时间进入暴露度较高与较低职业开始新工作的比例。图 7 给出年轻从业者的月度求职成功率（即从业者报告一份上月没有的工作），并按其进入的是高暴露还是低暴露职业分组。

![22—25 岁从业者在观测暴露度高与无 AI 暴露职业中的新工作入职情况，当前人口调查  上图显示进入高暴露与零暴露职业开始新工作的年轻从业者比例。下图在双重差分框架下度量两条序列之间的差距。](../../media/12a11839f6ee.webp)

<em>Figure 7：<b>22—25 岁从业者在观测暴露度高与无 AI 暴露职业中的新工作入职情况，当前人口调查
</b> 上图显示进入高暴露与零暴露职业开始新工作的年轻从业者比例。下图在双重差分框架下度量两条序列之间的差距。</em>

除 2020—2021 年的若干大幅波动外，两条序列在 2024 年出现肉眼可见的分化：年轻从业者被高暴露职业录用的相对概率下降。低暴露职业的求职成功率稳定在每月 2%，而进入最高暴露岗位的比例下降约半个百分点。后 ChatGPT 时期的平均估计是，高暴露职业的求职成功率相比 2022 年下降 14%，不过这仅在统计上勉强显著。（25 岁以上从业者不存在此类下降。）

这或许提供了 AI 对就业产生早期影响的某些信号，并与 Brynjolfsson 等的发现相呼应。但也存在若干替代解释。未被录用的年轻从业者可能留在原有岗位、转做别的工作，或重返校园。另一个与数据有关的保留意见是，岗位转换在调查中更容易出现测量误差。<sup>10</sup>

## 讨论

本报告提出一种理解 AI 劳动力市场效应的新度量，并研究其对失业与招聘的影响。一份工作的任务若理论上可由 LLM 完成、且在我们平台上被观察到以自动化、与工作相关的方式使用，其 AI 暴露度就越高。我们发现计算机程序员、客服代表与金融分析师位列暴露度最高之列。用美国调查数据，我们未发现最高暴露职业从业者的失业率受到影响，但有初步证据表明，22—25 岁从业者进入这些职业的招聘略有放缓。

我们的工作只是系统记录 AI 对劳动力市场影响的第一步。我们希望本报告采取的分析步骤，尤其是围绕覆盖度与反事实的部分，能随就业与 AI 使用新数据的出现而易于更新。一套确立下来的方法，或可帮助未来的观察者把信号与噪声区分开来。

当前工作仍有若干可改进之处。未来的更新会纳入我们的使用数据，形成经济中任务与岗位覆盖度不断演进的图景。Eloundou 等的度量也可更新，因为它对应的是 2023 年初的 LLM 能力。此外，鉴于围绕年轻从业者与劳动力市场新进入者的初步结果，一个关键的下一步或许是考察所学专业处于高暴露领域的应届毕业生如何在劳动力市场中前行。

## 附录

可[在此获取](https://assets.claude.com/e5f77fc0e77c0185110b5e4b909602791ae76eae.pdf)。

## 参考文献

Acemoglu, Daron and Pascual Restrepo, "Robots and Jobs: Evidence from US Labor Markets," <i>Journal of Political Economy</i>, 2020, 128 (6), 2188–2244.

Acemoglu, Daron, David Autor, Jonathon Hazell, and Pascual Restrepo, "Artificial intelligence and jobs: Evidence from online vacancies," <i>Journal of Labor Economics</i>, 2022, 40 (S1), S293–S340.

Appel, Ruth, Maxim Massenkoff, Peter McCrory, Miles McCain, Ryan Heller, Tyler Neylon, and Alex Tamkin, "Anthropic Economic Index report: economic primitives," 2026.

Autor, David H, David Dorn, and Gordon H Hanson, "The China syndrome: Local labor market effects of import competition in the United States," <i>American Economic Review</i>, 2013, 103 (6), 2121–2168.

Autor, David H, &amp; Thompson, N. (2025). Expertise. NBER Working Paper, (w33941).

Blinder, Alan S et al., "How many US jobs might be offshorable?," <i>World Economics</i>, 2009, 10 (2), 41.

Borusyak, Kirill, Peter Hull, and Xavier Jaravel, "Quasi-experimental shift-share research designs," <i>The Review of Economic Studies</i>, 2022, 89 (1), 181–213.

Brynjolfsson, Erik, Bharat Chandar, and Ruyu Chen, "Canaries in the coal mine? six facts about the recent employment effects of artificial intelligence," <i>Digital Economy</i>, 2025.

Eckhardt, Sarah and Nathan Goldschlag, "AI and Jobs: The Final Word (Until the Next One)," Economic Innovation Group (EIG), August 2025. Available at: [https://eig.org/ai-and-jobs-the-final-word/](https://eig.org/ai-and-jobs-the-final-word/)

Eloundou, Tyna, Sam Manning, Pamela Mishkin, and Daniel Rock, "Gpts are gpts: An early look at the labor market impact potential of large language models," arXiv preprint arXiv:2303.10130, 2023, 10.

Fujita, S., Moscarini, G., &amp; Postel-Vinay, F. (2024). Measuring employer-to-employer reallocation. <i>American Economic Journal: Macroeconomics</i>, 16(3), 1-51.

Gans, Joshua S. and Goldfarb, Avi, "O-Ring Automation," NBER Working Paper No. 34639, December 2025. Available at SSRN: [https://ssrn.com/abstract=5962594](https://ssrn.com/abstract=5962594)

Gimbel, Martha, Molly Kinder, Joshua Kendall, and Maddie Lee, "Evaluating the Impact of AI on the Labor Market: Current State of Affairs," Research Report, The Budget Lab at Yale, New Haven, CT October 2025. Available at: [https://budgetlab.yale.edu](https://budgetlab.yale.edu).

Graetz, Georg and Guy Michaels, "Robots at Work," <i>Review of Economics and Statistics</i>, 2018, 100 (5), 753–768.

Hampole, Menaka, Dimitris Papanikolaou, Lawrence DW Schmidt, and Bryan Seegmiller, "Artificial intelligence and the labor market," Technical Report, National Bureau of Economic Research 2025.

Handa, Kunal, Alex Tamkin, Miles McCain, Saffron Huang, Esin Durmus, Sarah Heck, Jared Mueller, Jerry Hong, Stuart Ritchie, Tim Belonax, Kevin K. Troy, Dario Amodei, Jared Kaplan, Jack Clark, and Deep Ganguli, "Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations," 2025.

Hui, Xiang, Oren Reshef, and Luofeng Zhou, "The short-term effects of generative artificial intelligence on employment: Evidence from an online labor market," <i>Organization Science</i>, 2024, 35 (6), 1977–1989.

Johnston, Andrew and Christos Makridis, "The labor market effects of generative AI: A difference-in-differences analysis of AI exposure," Available at SSRN 5375017, 2025.

Massenkoff, Maxim, "How predictable is job destruction? Evidence from the Occupational Outlook," 2025. <i>Working Paper.</i>

Ozimek, Adam, "Overboard on Offshore Fears," 2019. [https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3777307](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3777307)

Tamkin, Alex and Peter McCrory, "Estimating AI productivity gains from Claude conversations," 2025.

Tomlinson, K., Jaffe, S., Wang, W., Counts, S., &amp; Suri, S. (2025). Working with AI: measuring the applicability of generative AI to occupations. arXiv preprint arXiv:2507.07935.
---

## 注释

<sup>1</sup>岗位离岸外包可能性：Blinder 等（2009）与 Ozimek（2019）；政府增长预测：Massenkoff（2025）；机器人：Graetz 与 Michaels（2018）及 Acemoglu 与 Restrepo（2020）；中国冲击：Autor 等（2013）与 Borusyak 等（2022）。

<sup>2</sup>Brynjolfsson 等（2025）用 Eloundou 等（2023）的任务暴露度度量与 ADP 薪资数据，比较 AI 暴露度高低不同职业从业者的就业趋势。Johnston 与 Makridis（2025）用美国行政数据做了类似的任务层面分析，但把处理组汇总到行业层面。Hui 等（2024）研究 Upwork 上的自由职业岗位如何回应 ChatGPT 与先进图像生成工具的发布，在每款工具发布日前后，对比直接受影响类别与未受影响类别的从业者。Hampole 等（2025）用历史上的高校招聘网络作为企业层面 AI 采用的工具变量：历史上从那些毕业生后来进入 AI 相关岗位的高校招聘的企业，采用成本更低。

<sup>3</sup>我们的任务级与职业级暴露度度量可以方便地纳入其他使用数据，并扩展到不同国家。我们打算随时间把这套方法应用到新的场景中。

<sup>4</sup>在他们的框架里，「直接暴露」任务指借助 LLM 能在一半时间内完成的任务（有 2000 词输入上限，且无法获取近期事实）。「借助工具后暴露」任务指同样能获得该加速、但 LLM 可调用软件（例如用于信息检索与图像处理）的任务。未暴露任务则无法用 LLM 把耗时缩短 50% 或以上。

<sup>5</sup>我们使用此前两期 Anthropic 经济指数数据集，覆盖 2025 年 8 月与 11 月的使用情况。对于语义高度相似的 O*NET 任务，我们把计数在它们之间分摊。

<sup>6</sup>每一步都涉及判断取舍。Eloundou 等（2023）的度量该以 {0, 0.5, 1} 还是别的形式纳入？什么决定「显著」使用？对于看似与高使用量任务非常相似、却因过于罕见而未被经济指数抽样单独捕捉的任务，该如何处理？相比辅助性使用，自动化工作流该多算多少？我们在附录中展开的一点令人安心：对这些问题采取多种处理方式后，岗位暴露度的 Spearman（秩—秩）相关都极高。

<sup>7</sup>为把 O*NET-SOC 编码对应到 CPS 的 occ1990 编码，我们使用 [Eckhart 与 Goldschlag（2025）](https://eig.org/ai-and-jobs-the-final-word/)提供的对照表。

<sup>8</sup>我们在[附录](https://assets.claude.com/e5f77fc0e77c0185110b5e4b909602791ae76eae.pdf)中从三方面进一步探讨。首先，考察界定处理组所用的百分位阈值是否有影响，从中位数变到 95 分位；在所有情况下影响都持平或为负（即暴露组失业率下降）。接着专门关注年轻从业者，即 Brynjolfsson 等（2025）所取的 22 至 25 岁人群。最后，用劳工部失业保险申领人数据而非 CPS 调查答复来度量失业。在所有扩展中，我们都未发现对暴露岗位有清晰影响。

<sup>9</sup>这一区间较宽，因为作者给出了相对多个反事实的估计。6 个百分点的下降对应于「就业增长持平」这一反事实；16 个百分点的估计则来自比较同一企业中不同职业的相似从业者这一设计。

<sup>10</sup>见 Fujita 等（2024）。
---

## 致谢

Ruth Appel、Tim Belonax、Keir Bradwell、Andy Braden、Dexter Callender III、Miriam Chaum、Madison Clark、Jake Eaton、Deep Ganguli、Kunal Handa、Ryan Heller、Lara Karadogan、Jennifer Martinez、Jared Mueller、Sarah Pollack、David Saunders、Carl De Torres、Kim Withee、Jack Clark。

我们另外感谢 Martha Gimbel、Anders Humlum、Evan Rose 与 Nathan Wilmers 对本报告早期版本提供的反馈。

## 引用

```
@online{massenkoffmccrory2026labor,
 author = {Maxim Massenkoff and Peter McCrory},
 title = {Labor market impacts of AI: A new measure and early evidence},
 date = {2026-03-05},
 year = {2026},
 url = {https://www.anthropic.com/research/labor-market-impacts},
}
```
