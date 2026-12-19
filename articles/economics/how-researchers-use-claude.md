---
title: "AI 助力科学发现：研究者如何使用 Claude"
lang: zh
source: "https://www.anthropic.com/research/how-researchers-use-claude"
published: 2026-11-05
updated: 2026-11-13T17:02:43.413Z
categories: ["economics"]
tags: ["Discovery", "How people use AI", "Economic Index", "Productivity", "Claude Code"]
---

# AI 助力科学发现：研究者如何使用 Claude

> 发布时间：2026-11-05 ｜ 分类：经济学

**摘要：** 我们分析了 20.7 万次研究会话，以了解 Claude 在科学中的用法、为何某些任务用得更多，以及 AI 可能如何加快发现。

> 原文：[https://www.anthropic.com/research/how-researchers-use-claude](https://www.anthropic.com/research/how-researchers-use-claude)

<em><i>Johannes Hermle*、Ben Jones*、Lukas Althoff*、Ryan Heller、Thomas Lyttelton、Carolyn Stein、Nathan Wilmers、Maxim Massenkoff、Peter McCrory</i></em>

<em><i>*报告主笔作者</i></em>

## 总结

- <b>我们测量什么。</b>AI 本可加快科学发现，但能快多少，取决于 AI 能做什么、以及科学家怎么用它。我们用保护隐私的方法，研究 20.7 万次 Claude 与 Claude Code 研究会话，以理解 Claude 在各科学领域与研究任务中的使用情况。开展这项研究，是为了帮助公众更好地了解当下 AI 用于科学的状况，并评估 AI 未来可能对科学发现产生的影响。
- <b>科学家在哪里用 Claude。</b>按各领域研究者人数折算，Claude 在形式科学（如计算机科学、数学与统计学）中用得更多，在健康与以实验室为基础的物理科学中用得更少。科学家主要用 Claude 分析数据与写作。仅数据分析一项就占 Claude 上约三分之一、Claude Code 上近一半的会话。他们较少用它来产生想法与收集数据，尽管在配套调查中，他们把这两类任务列为对科学发现最重要。不过，专为科研设计的 AI 工具有望缩小「科学家实际用 AI 做的任务」与「他们认为最重要的任务」之间的差距。例如在 Claude Science 上，构思产生所占的使用份额约为 Claude 上的两倍。
- <b>Claude 的使用如何跟随 AI 能力。</b>我们构造了一项度量，衡量 AI 在理论上能把每项研究任务做得多好。AI 最适合的任务（该度量上前 20%）所获 Claude 使用量，是按研究者投入时间所预测的两到四倍。AI 最不适合的任务（后 20%，包含大部分体力工作）几乎无人使用。各领域也呈现同样规律：AI 能很好完成许多任务的领域，如计算机科学与统计学，用 Claude 更多。
- <b>这对科学发现的速度可能意味着什么。</b>我们用一个简单模型探讨 AI 能把研究加速到何种程度。若现有 AI 能力被广泛采用，某些领域的研究产出可能翻倍。若 AI 能承担全部非体力研究工作，计算机科学与统计学等领域的产出最多可提升 15 倍，而受物理瓶颈制约的台架科学（如化学与生物学）则提升三到四倍。在我们对积极使用 AI 的研究者的调查中，约 40% 预期 AI 模型到 2030 年能独立完成完整研究项目。

## 引言

科学曾被称为「无尽的前沿」（Bush 1945）。但我们探索这片前沿的速度，历来受一种稀缺资源限制：人类研究者的时间与才华。人工智能有望通过放大研究者所能做的事来松动这一限制，同时改变发现的过程与探索的节奏（Wang 等 2023；Amodei 2024）。少有 AI 应用能比这更关乎人类福祉。鉴于研究相比经济中多数部门高度依赖认知，AI 在这一领域的影响可能特别大、也来得特别早。

近来的例子显示 AI 在科学发现中正扮演越来越重要的角色。在结构生物学中，AlphaFold 预测了逾 2 亿种蛋白质的三维形状（Jumper 等 2021；Varadi 等 2024），其创作者共同获得 2024 年诺贝尔化学奖。在材料科学中，GNoME 预测出 38 万种稳定的新晶体（Merchant 等 2023）。在数学中，研究者用 AI 系统协助解决了数十年的 Erdős 问题、给出某道千禧年大奖难题的潜在证明，并在从开放猜想到验证里程碑式证明等其他重大问题上取得进展（Anthropic 2026a、2026b；OpenAI 2026a、2026b；Tsoukalas 等 2026）。

除这些进展外，多数科学进步涉及许多专门化、彼此关联的研究任务，且这些任务在不同领域间差异很大。AI 能在多大程度上加速科学发现，不仅取决于 AI 的能力，也取决于它在这些任务上的采用情况。本报告用保护隐私的基础设施研究 Claude、Claude Code 与 Claude Science 的科学用途，记录使用量在领域与任务间的差异，找出解释这些使用模式的原因，并勾勒 AI 可能加速研究的若干情景。

Claude 在科学中的使用因领域而异。按研究者人数折算，计算机科学、数学与统计学等形式科学使用 Claude 更重，而健康与以实验室为基础的物理科学用得更少。就研究任务而言，科学家更多用 Claude 分析数据与写作，较少用于收集数据或产生想法与假设。这与配套科学家调查中自报的 AI 使用情况一致。

为理解这些差异，我们构造了一项理论 AI 能力度量。在该度量上得分更高的任务与领域，Claude 使用量也更高。这些任务往往更偏认知性质，也更适合强化学习——即 AI 从反复尝试的反馈中学习。简言之，科学家似乎在 AI 最管用的地方用它。

基于这些发现，我们勾勒了 AI 可能加速科学进步的若干情景。以当前能力，某些领域的研究产出最多可翻倍，主要来自任务层面的增强。我们调查中的研究者预期未来能力会强大得多。在一个 AI 完全自动化所有非体力工作的假想情景里，计算机科学或统计学这类高度认知的领域产出最多可提升 15 倍。由于加速潜力最大的领域中包括产出 AI 本身的那些，这些收益可能形成额外的反馈回路：更快的 AI 研究产出更强的 AI，又进一步加速研究。

更快的科学发现固然能给人类带来可观收益，但 AI 驱动的研究也伴随风险与不确定性。更少的人工监督可能导致追求危险或不合伦理的研究。AI 也可能重塑研究者的职业，让研究工作变得更有或更无回报，并改变人类求知之举所附带的意义感。

## 我们如何开展这项研究

69 美元，[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)。

测量分两步。第一个分类器判断某次会话记录是否涉及科学工作；第二个分类器再把这些记录归入 SciNet 分类体系中的领域、子领域与任务。SciNet 含 7,262 项任务，横跨 34 个领域与 318 个子领域。体系中有些任务（如起草稿件）为所有领域通用，另一些则专属个别领域或子领域。例如在该体系中，「预测光吸收与发射光谱」这一任务专属于材料科学。这些任务合起来覆盖产出一项新研究发现的全过程。

主样本由 2026 年 8 月 2 日至 9 月 30 日消费者套餐上的 207,049 次会话构成，均已被归入某一科学领域与某类研究任务：其中 128,914 次来自 Chat 与 Cowork 这两个面向对话与知识工作的通用界面（下文合称「Claude」），78,135 次来自 Claude Code——一款直接操作用户文件、编写并运行代码的智能体式编程工具。我们还研究了 Claude Science 会话的补充样本。样本构造细节见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)。

把使用数据与结构化的研究任务分类体系结合，使我们能研究哪些领域采用 Claude、以及用在研究过程的哪些环节。这项工作加入了越来越多试图量度 AI 技术用于科学发现之采用情况的研究（Kobak 等 2025；Liang 等 2025；Hao 等 2026；Codreanu 等 2026）。

## Claude 的使用在各科学领域间如何变化

我们先描述 Claude 使用量在科学领域间的差异。图 1 把某领域所占会话份额与该领域在全球研究者中的份额对比，以此看各领域的相对使用强度。<sup>1</sup>在 Claude 上，按会话份额计最大的三个领域是计算机科学（11.9%）、工程学（8.4%）与医学（7.7%），它们按全球研究者人数也在最大之列。<sup>2</sup>总体上，研究者份额更大的领域往往也占更大的 Claude 会话份额（双对数相关 0.79）。

然而各领域的 Claude 使用量不能只用研究者人数解释。图 1 中，位于 45 度线上方的领域相对其规模使用偏高，线下方则偏低。形式科学（含计算机科学、数学与统计学）的相对使用尤其高，社会科学也高。相比之下，化学这类工作常在实验室里进行的物理科学，相对使用往往偏低；按会话量排第三的医学同样偏低，其研究者大量时间花在患者身上。

在 Claude Code 上，使用量与领域规模的关系较弱（与研究者人数的双对数相关 0.62），且集中在更偏定量的领域。计算机科学虽只占全球研究者的 4.3%，却独占 Claude Code 会话的 32.7%。<sup>3</sup>数学与统计学等其他形式科学相对使用也高。艺术与人文学科以及社会科学相对使用偏低，经济学这一相对定量的领域除外。

![Claude 在各科学领域的使用。每个点代表一个领域。横轴为该领域的研究者份额，纵轴为其研究会话份额，均取对数刻度。上图为 Claude 的会话，下图为 Claude Code 的会话。](../../media/a48b31427c9b.webp)

<em>Figure 1：<b>Claude 在各科学领域的使用。</b>每个点代表一个领域。横轴为该领域的研究者份额，纵轴为其研究会话份额，均取对数刻度。上图为 Claude 的会话，下图为 Claude Code 的会话。</em>

在比较这 34 个领域内 318 个子领域的使用量时，我们观察到类似规律（图 2）。<sup>4</sup>这一更细的子领域视角显示，人工智能与机器学习格外突出：尽管只占全球研究者的 1.2%，却占 Claude 会话的 5.0%、Claude Code 会话的 15.2%。更一般地说，无论属于哪个宽泛科学门类，计算类子领域都在采用最强之列，如计算生物学、计算语言学与计算神经科学。机器人学的相对使用也高，大概因它虽聚焦物理系统，却大量依托计算方法。

![Claude 在各科学子领域的使用。每个点代表一个子领域。横轴为子领域的研究者份额，纵轴为其研究会话份额，均取对数刻度。上图为 Claude 的会话，下图为 Claude Code 的会话。出于隐私考虑，账号过少的子领域不予显示。](../../media/cac1baff4df5.webp)

<em>Figure 2：<b>Claude 在各科学子领域的使用。</b>每个点代表一个子领域。横轴为子领域的研究者份额，纵轴为其研究会话份额，均取对数刻度。上图为 Claude 的会话，下图为 Claude Code 的会话。出于隐私考虑，账号过少的子领域不予显示。</em>

## Claude 的使用在各类研究任务间如何变化

除了弄清哪些领域在用 Claude，我们还想弄清科学家拿它做什么。研究包含许多不同任务，从生成假设、分析数据到把发现写成研究论文。为更清楚地辨识 Claude 如何支撑科学发现，我们研究使用量在这些任务间的差异。为此，把每次会话归入 SciNet 的 7,262 项任务之一。这些任务可以是所有领域通用的（如起草稿件），也可专属某些领域或子领域（如做差异基因表达分析以比较肿瘤亚型，它关联到癌症生物学）。该体系区分「研究者为产出新科学发现所做的研究任务」与「非研究任务」，后者如教学、同行评审以及对院系或领域的服务。<sup>5</sup>我们把分析限定在横跨八大类的研究任务：(1) 数据分析，(2) 写作与传播，(3) 数据收集，(4) 阅读与知识获取，(5) 理论分析，(6) 设计与开发（软件、材料与创作物），(7) 构思与假设生成，(8) 其他，如研究管理。

对每个任务类别，我们分别计算其在 Claude 与 Claude Code 会话中的份额。为判断某一类别的使用是高是低，我们参考 SciNet 估计的研究者通常花在该类别上的时间份额。这些时间估计基于一个 LLM 分类器，并用记录每项任务所耗研究者时间的湿实验室研究方案、以及数千篇学术论文中任务的出现频次加以验证（见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。这提供了一个基准，用以评估 Claude 使用量在各类别间的分布是跟随还是偏离研究者的时间分配。

<b>按任务类别划分的使用。</b>数据分析任务在绝对量上使用最高，且相对研究者时间被过度代表。数据分析占 Claude 会话的 33.7%、Claude Code 会话的 48.1%，而研究者时间占比为 27.6%。写作与传播任务的使用也高，尤其在 Claude 上（32.0%，对比研究者时间 16.0%）。<sup>6</sup>数据收集任务相对使用偏低：占研究者时间的 28.6%，却仅占 Claude 会话的 11.5% 与 Claude Code 会话的 11.9%。对存在物理障碍的任务，如临床或生化数据采集，这种代表性不足尤为明显。可依赖更数字化流程的数据收集任务（如检索档案文献或文本）代表性不足较轻，而纯数字化的数据收集任务（如采集在线数据）甚至可能被过度代表。构思与假设生成任务的使用也低，占 Claude 会话 4.2%、Claude Code 会话 2.1%，而研究者时间为 7.1%。

![Claude 按科学任务类别的使用。每行代表八大任务类别之一。橙色条为各类别在 Claude 研究会话中的份额；蓝色条为 Claude Code 研究会话的同一指标。黑线为按 SciNet 计算的研究时间估计份额（见[附录)(https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。](../../media/73e646f12b5e.webp)

<em>Figure 3：<b>Claude 按科学任务类别的使用。</b>每行代表八大任务类别之一。橙色条为各类别在 Claude 研究会话中的份额；蓝色条为 Claude Code 研究会话的同一指标。黑线为按 SciNet 计算的研究时间估计份额（见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。</em>

<b>把观测使用量与调查证据对照。</b>除分析 Claude 与 Claude Code 会话外，我们还调查了 528 位科学家，其自报 AI 使用情况与我们在会话中观察到的规律一致。样本以生命与健康科学领域中积极采用 AI 的研究者为主。<sup>7</sup>与图 3 所示 Claude 使用规律一致，受访者自报的 AI 使用在数据分析、写作与传播上最高，在构思与假设生成、数据收集上较低。受访者也报告在数据分析、写作与传播上更多以共享或委托方式使用 AI（图 4）。

调查还问了哪些类别对产出重要研究成果最要紧。受访者把构思与假设生成排第一、数据收集排第二。值得注意的是，这两类在自报使用量与 Claude 会话中都被低估。低估的原因可能各不相同：数据收集大体是物理性的，构思则不是。对构思而言，科学家可能更愿意自己想点子，或觉得 AI 能力有限。我们的数据也可能少计了构思，因为它往往织进许多其他研究任务里、难以分类。但 AI 在高层次构思上或许确实更弱，比如选择该追哪个研究问题、以及设计一项研究来回答它。

![研究者自报的 AI 使用。左图显示四类研究任务上，处于从「不用」到「自主」各使用层级的受访者百分比。右图显示受访者如何评价各类别对产出重要研究成果的重要性（在四类中分配 100 分）。](../../media/ce31e891f568.webp)

<em>Figure 4：<b>研究者自报的 AI 使用。</b>左图显示四类研究任务上，处于从「不用」到「自主」各使用层级的受访者百分比。右图显示受访者如何评价各类别对产出重要研究成果的重要性（在四类中分配 100 分）。</em>

<b>Claude Science 在生物学与生物医学上的使用。</b>Claude 与 Claude Code 是通用界面，而面向科学的专用 AI 工具正日益可得。为研究这类工具是否支撑更专门、更高要求的研究，我们用保护隐私的分析基础设施，比较 Claude Science 上与 Claude、Claude Code 上的生物学与生物医学工作。

Claude Science 把 Claude 接到许多原本彼此割裂的研究工具与数据库上，起到整合并加速科学工作流的作用。科学家为在研究中组合不同工具与数据库，往往得用不同平台，各有独特的数据结构或查询语言。例如，研究现有药物能否作用于某一特定蛋白的生物学家，通常要分别查询关于该蛋白功能、结构、已测试过的化合物，以及相关药物试验或论文的独立数据库。Claude Science 把这些并成一条工作流。

Claude Science 的使用集中在生命科学。前两大领域是生物医学科学与生物学，合计占会话的 50% 以上。在这些领域内，我们评估哪些任务相对于 Claude 所执行的任务最被过度代表。

我们发现，研究者用 Claude Science 做的任务比 Claude 更专门（图 5）。例如「为蛋白—蛋白或蛋白—配体相互作用提出机制模型」这一任务，在 Claude Science 上出现的概率是 Claude 上的 5.6 倍。该任务要在单个分子接触的层面上解释一个蛋白如何与另一蛋白、或与药物之类小分子结合。Claude Science 很适合这项任务，因为它能从多个相连数据库收集蛋白结构与结合数据，把它们合成一个可检验的相互作用模型。相比之下，Claude Science 较少用于起草稿件、与合作者协调这类通用任务。此外我们发现，构思与假设生成占 Claude Science 会话的 8%，与这些任务所占研究者时间份额大致相当，说明面向科学的专用 AI 工具能促进更复杂、更有创造性的工作。

![Claude Science 在领域与任务上的使用。上图按占全部 Claude Science 研究会话的份额列出前 10 个领域。下图显示在生物学与生物医学科学内，Claude Science 相对 Claude 最典型与最不典型的任务，计算方式为：（该任务在这些领域的 Claude Science 研究会话中的份额）/（其在这些领域的 Claude 研究会话中的份额）。](../../media/61a9e87f5011.webp)

<em>Figure 5：<b>Claude Science 在领域与任务上的使用。</b>上图按占全部 Claude Science 研究会话的份额列出前 10 个领域。下图显示在生物学与生物医学科学内，Claude Science 相对 Claude 最典型与最不典型的任务，计算方式为：（该任务在这些领域的 Claude Science 研究会话中的份额）/（其在这些领域的 Claude 研究会话中的份额）。</em>

聚焦生物医学科学与生物学，并采用[既有工作](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)（Appel 等 2026）提出的经济原语框架中的度量，我们发现 Claude Science 上的任务比 Claude 与 Claude Code 上的更长、更复杂、执行得也更自主（图 6）。这与专用 AI 工具被用于要求更高的任务一致。<sup>8</sup>Claude Science 会话所含的工作，若无 AI 需耗的人工工时接近 Claude 与 Claude Code 上工作的两倍。其内容也更进阶：据估计 Claude Science 使用量中逾 80% 需要博士级训练（20 年教育），其他界面约为 50—70%。Claude Science 会话中逾 70% 以高度 AI 自主性完成，远高于 Claude（23.7%），也略高于 Claude Code（64.1%）。

![生物学与生物医学科学中的使用特征。比较在 Claude、Claude Code 与 Claude Science 上完成的任务的人工任务时间、博士级内容与自主程度。带斜纹的橙色与蓝色条，是把 Claude 与 Claude Code 所执行的子领域与任务重新加权，使之与 Claude Science 的相对齐。](../../media/2232e286da9d.webp)

<em>Figure 6：<b>生物学与生物医学科学中的使用特征。</b>比较在 Claude、Claude Code 与 Claude Science 上完成的任务的人工任务时间、博士级内容与自主程度。带斜纹的橙色与蓝色条，是把 Claude 与 Claude Code 所执行的子领域与任务重新加权，使之与 Claude Science 的相对齐。</em>

<b>Claude 使用的产出物。</b>最后，用 Claude 产出的成果物在领域间呈现清晰差异（图 7）。<sup>9</sup>文档、报告或学术论文等文字类成果物，在社会科学与人文学科中相对自然与形式科学更常见；反过来，代码、软件输出与数据等技术类成果物在自然与形式科学中更频繁。健康科学在产出物类型上总体更接近社会科学。技术类成果物在 Claude Code 上的常见度约为 Claude 上的两倍，但各领域间的总体规律相似（见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。

![Claude 产出的成果物。Claude 上产出文字类与技术类成果物的会话份额，按领域划分。领域按文字类与技术类成果物份额之差排序。](../../media/22dd570e46c1.webp)

<em>Figure 7：<b>Claude 产出的成果物。</b>Claude 上产出文字类与技术类成果物的会话份额，按领域划分。领域按文字类与技术类成果物份额之差排序。</em>

## 使用量与能力的关系

AI 使用量会跟随 AI 能力吗？领域规模能解释 Claude 使用差异的一部分，但不是全部。例如计算机科学研究者用 Claude 远超该领域规模所预测，营养学研究者则远低于预测。同样，研究者把自己的时间花在哪儿，也不能完全预测他们在哪儿用 Claude 最多。某些宽泛任务类别（如数据分析与写作）的使用份额远高于其研究时间份额，另一些（如数据收集、构思与假设生成）则远低于。这里，我们检验这些使用差异是否反映了 AI 实际能做的事。

为量度任务专属的 AI 能力，我们先用 LLM 分类器构造能力分数。对每项任务，SciNet 都给出科学家完成该任务所需执行的一串具体步骤。例如在化学里，有一项任务是纯化反应混合物，其中一步是装填色谱柱。分类器会看到分类体系中成对出现的步骤，并被问及哪一个 AI 能做得更好。我们用 Bradley–Terry 模型汇聚这些两两比较——正是国际象棋按对局结果排名的 Elo 等级分背后的模型。某一步赢得比较时分数上升，输掉则下降。再把每项任务的各步骤取平均，得到任务级分数（细节见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。我们把这一度量称为<i>理论 AI 能力</i>，把某项任务的具体分数称为其<i>AI 能力分数</i>。

为比较任务间的使用量，我们问：相对研究者花在某任务上的时间，Claude 在该任务上的使用是偏高还是偏低。例如，某任务占研究者 5% 的时间却占 Claude 会话的 10%，就意味着使用量是预期的两倍，比值为 2。比值为 1 表示 Claude 使用量与研究者投入时间相称；低于 1 表示按该任务所占研究时间衡量，Claude 用得比预期少。

图 8 显示，这一使用比值随任务的 AI 能力分数陡升。对能力分数最低 20% 的任务，如纯化反应混合物、做参与式观察，Claude 几乎不用。在能力分数中位数处，比值约为 1，即使用量与研究者时间相称。对能力分数最高 20% 的任务，如数据可视化、应用统计检验，相对研究者通常花在这些任务上的时间，Claude 上的使用约为两倍、Claude Code 上约为四倍。这些规律说明，科学家对 Claude 的使用紧贴 AI 能力分数。Claude Code 上更陡的梯度，反映它聚焦能力分数更高的计算类工作。

![Claude 使用与理论 AI 能力。纵轴为各能力五分位组中任务的使用比值，计算方式是这些任务所占研究会话份额除以按 SciNet 估计的研究时间份额。横轴为任务的 AI 能力分数（百分位）。橙点为 Claude 上各 AI 能力五分位组任务的平均使用比值，蓝点为 Claude Code 的同一指标。](../../media/9361a82c742e.webp)

<em>Figure 8：<b>Claude 使用与理论 AI 能力。</b>纵轴为各能力五分位组中任务的使用比值，计算方式是这些任务所占研究会话份额除以按 SciNet 估计的研究时间份额。横轴为任务的 AI 能力分数（百分位）。橙点为 Claude 上各 AI 能力五分位组任务的平均使用比值，蓝点为 Claude Code 的同一指标。</em>

理论 AI 能力在任务间出现差异，原因很多。为理解这些差异，我们把每项任务的 AI 能力分数与三组由 LLM 导出的任务特征联系起来：其是否适合强化学习（RL）、工作以认知／人际／物理为主、以及监管限制是否制约 AI 使用（图 9；定义与数据来源见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。

先看 RL 适用性。在 RL 中，AI 模型反复尝试某任务、成功时获得奖励，从而学会执行该任务。当成功易于核验、能在计算环境中仿真出大量样例、且反馈能迅速给出时，任务就特别适合 RL（Lambert 等 2024；Guo 等 2025）。我们用 SciNet 中与 RL 相关的这三个成分的任务专属度量，汇总成单一指数。任务的能力分数与其 RL 指数分数高度相关（相关 0.78），而后者是独立分类得出的。这说明 AI 在 RL 最容易施加的研究任务上最强。

其他重要任务特征关乎工作本身性质。有些研究任务根本上是认知性的，另一些则要求物理动作或人际接触。物理任务总体上超出纯认知机器的能力范围；监管限制也可能制约 AI 使用。以认知工作为特征的任务，AI 能力分数更高（相关 0.69）；相反，含更多体力工作的研究任务 AI 能力分数更低（−0.57）。含人际工作（−0.31）、或涉及对 AI 使用的监管限制（−0.38）的研究活动，分数也往往偏低。

![理论 AI 能力与其他任务特征。研究任务的 AI 能力分数百分位与该任务其他特征之间的相关性。](../../media/07319fef5642.webp)

<em>Figure 9：<b>理论 AI 能力与其他任务特征。</b>研究任务的 AI 能力分数百分位与该任务其他特征之间的相关性。</em>

同样的任务特征也能预测研究者对某项任务使用 Claude 的多少（图 10）。对 RL 适用性最低五分之一的任务，Claude 几乎不用。对最高五分之一的任务，Claude 使用相对研究者投入时间被不成比例地放大：Claude 上两倍、Claude Code 上四倍。这与 Claude 使用量同 AI 能力分数总体上的关联相似——能力前 20% 的任务同样吸引了两到四倍于预期的使用。

在以认知为主的任务上，Claude 的使用也不成比例地高；相反，在体力与人际任务上使用量低。在监管壁垒限制 AI 协助的任务上，Claude 使用也偏低。总体上，在高度专门化的研究任务谱系上，使用量与能力度量紧密相关。

![Claude 使用与任务特征。每个面板考察一种任务特征。纵轴为在该特征上得分不同的任务组（「分箱」）的使用比值，横轴为该特征强度的度量。橙点为 Claude 上各分箱任务的平均使用比值，蓝点为 Claude Code 的同一指标。位于零处的点表示为保护隐私而隐藏的分箱，因为该使用量由过少账号贡献。](../../media/7b208bec52f4.webp)

<em>Figure 10：<b>Claude 使用与任务特征。</b>每个面板考察一种任务特征。纵轴为在该特征上得分不同的任务组（「分箱」）的使用比值，横轴为该特征强度的度量。橙点为 Claude 上各分箱任务的平均使用比值，蓝点为 Claude Code 的同一指标。位于零处的点表示为保护隐私而隐藏的分箱，因为该使用量由过少账号贡献。</em>

不同科学领域依赖不同的研究活动组合。细粒度研究任务上「使用量与能力分数相关」这一点，能否解释为何某些领域用 Claude 更多？我们的数据显示能：一个子领域的人均 Claude 使用量，往往随其任务平均 AI 能力分数上升（Claude 相关 0.45，Claude Code 相关 0.57），如图 11 所示。

各门类之间也存在可观差异，说明 Claude 使用量还受 AI 能做什么之外的因素影响。相比其任务的 AI 能力分数，健康科学研究者用 Claude 偏少，可能因为医疗数据与研究的监管限制了 AI 的使用或使其更难整合。形式科学、社会科学以及艺术与人文学科的研究者，用 Claude 多于 AI 能力分数所预测；这些领域的工作大量通过文本与代码完成，很可能便利了 AI 工具的采用。物理科学与生命科学中的 Claude 使用总体更贴近 AI 能力分数，尽管个别子领域会偏离。

![各子领域的 Claude 使用与理论 AI 能力。两个面板都把每个子领域画作一个点，大小按该子领域研究者人数。纵轴为按对数刻度的人均使用量；人均使用量按子领域的研究会话份额除以其在总研究者中的份额计算。横轴为子领域的 AI 能力分数，按其全部研究任务以研究者工时加权汇总得出。黑线为最佳拟合，各面板报告按子领域规模加权的相关系数。左图为 Claude 研究会话的结果，右图为 Claude Code 研究会话的结果。](../../media/71d5bc43fb0f.webp)

<em>Figure 11：<b>各子领域的 Claude 使用与理论 AI 能力。</b>两个面板都把每个子领域画作一个点，大小按该子领域研究者人数。纵轴为按对数刻度的人均使用量；人均使用量按子领域的研究会话份额除以其在总研究者中的份额计算。横轴为子领域的 AI 能力分数，按其全部研究任务以研究者工时加权汇总得出。黑线为最佳拟合，各面板报告按子领域规模加权的相关系数。左图为 Claude 研究会话的结果，右图为 Claude Code 研究会话的结果。</em>

理论 AI 能力还能预测研究者允许 Claude 自主工作到什么程度。图 12 显示，自主使用与子领域的理论 AI 能力相关。换言之，理论 AI 能力更强的子领域不仅用 AI 更多，用得也更自主。

![各子领域的 AI 自主性与理论 AI 能力。两个面板都把每个子领域画作一个点，大小按该子领域研究者人数。左图为 Claude 的研究会话，右图为 Claude Code 的研究会话。纵轴为按会话量加权的该子领域会话平均自主性分数，横轴为该子领域任务的平均理论能力（同样按使用量加权）。未被任何会话覆盖的任务不纳入分析，因为无法给它们打自主性分数。为可读性，离群子领域被略去，但仍计入最佳拟合线与相关系数计算。相关性按子领域规模加权。](../../media/f371cce59776.webp)

<em>Figure 12：<b>各子领域的 AI 自主性与理论 AI 能力。</b>两个面板都把每个子领域画作一个点，大小按该子领域研究者人数。左图为 Claude 的研究会话，右图为 Claude Code 的研究会话。纵轴为按会话量加权的该子领域会话平均自主性分数，横轴为该子领域任务的平均理论能力（同样按使用量加权）。未被任何会话覆盖的任务不纳入分析，因为无法给它们打自主性分数。为可读性，离群子领域被略去，但仍计入最佳拟合线与相关系数计算。相关性按子领域规模加权。</em>

## AI 下的研究加速情景

科学与技术进步的节奏，取决于好点子以及追逐点子的手段。历史上，两者都受人类能力所限。研究者就那么多，每人能用来提出假设、设计合适检验、跑分析、综合发现的时间也就那么多。

AI 可以从两方面松动这些约束。其一，接手研究者如今在做的工作，让他们能追逐更多想法；其二，贡献研究者本来未必想得到的点子。第二点最终可能最要紧，但难量度得多，因此我们的分析聚焦第一点。

### 方法

我们考虑三种由 AI 带来的科学加速情景。情景 1 假定当前 AI 能力被广泛采用，采用程度据我们的调查与 AI 能力分数估计。情景 2 与 3 是假想未来：AI 完全自动化 75% 或 100% 的非体力研究步骤——即 SciNet 中构成每项研究任务的单个动作——从 AI 能力分数最高的步骤开始。在三种情景中，研究者仍执行体力步骤。这些是说明性情景，并非预测。它们展示体力工作、理论 AI 能力与 AI 成本可能如何塑造科学研究的加速，以及哪些领域加速最大。

对每种情景，我们报告两项度量。第一项是<i>AI 份额</i>：在一项研究中，AI 可接手的研究者时间占比。给定研究者当前的时间分配，它衡量 AI 能释放多少人类研究时间，且直接由上述分析推出。研究者可把释放出的时间转投其他工作，从而提高研究产出。第二项度量<i>加速倍数</i>估计这一增益：在固定研究预算下，相对无 AI 时研究产出的增幅。它告诉我们同样预算能多产出多少研究成果。释放出的时间并不一比一转化为更多产出，既因为研究者会把精力转向 AI 帮得较少的工作，也因为 AI 本身有成本。

我们用调查构造情景 1 的 AI 份额；调查记录了五级 AI 使用：不用、辅助、共享、委托、自主。我们假定这五级对应 AI 接手某任务步骤上研究者时间的 0%、25%、50%、75% 与 100%。在每个任务类别内，按 AI 能力分数给任务步骤排序，再按调查所报的相同比例把使用级别分配给各步骤，最高级别给分数最高的步骤。以构思与假设生成为例，17% 的回答报告不用 AI，53% 报告辅助使用。于是构思任务步骤中 AI 能力分数最低的 17% 被赋为零 AI 份额，随后 53% 赋为 25%，依此类推沿量表向上。由于受访者很可能是 AI 重度采用者，我们把他们所报使用量当作「AI 今天能做什么」的代理。最后，把 AI 释放出的研究者时间从步骤汇总到领域（见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)）。

6a [附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)描述了模型与假设。

![AI 释放的研究时间与研究加速。每行是一个领域。左图把各领域按 AI 可接手的研究者时间估计份额排序：圆圈为当前能力的估计；菱形为自动化 75% 非体力步骤时释放的时间份额；三角形为自动化 100% 非体力步骤时的份额。右图显示给定该领域研究预算下的研究加速，横轴为三种情景中有 AI 时的研究产出相对无 AI 产出的倍数（1x 表示无变化）。](../../media/1bf0c6902194.webp)

<em>Figure 13：<b>AI 释放的研究时间与研究加速。</b>每行是一个领域。左图把各领域按 AI 可接手的研究者时间估计份额排序：圆圈为当前能力的估计；菱形为自动化 75% 非体力步骤时释放的时间份额；三角形为自动化 100% 非体力步骤时的份额。右图显示给定该领域研究预算下的研究加速，横轴为三种情景中有 AI 时的研究产出相对无 AI 产出的倍数（1x 表示无变化）。</em>

### 情景 1：当前能力

以当前能力、若被广泛采用，AI 可接手产出一项新研究所需研究者时间的 27—52%，各领域中位数为 38%（图 13 左图）。这些份额对应研究加速从艺术 1.35x、人类学 1.36x、化学 1.41x，到计算机科学 1.96x 与统计学 2.02x（图 13 右图）。加速之所以有限，是因为今天 AI 的工作多为辅助或共享而非自主，研究者几乎在每一步上仍要花不少时间。即便工作几乎全是认知性的、对 AI 准备最充分的领域，也只达到约 2x 加速。这些估计假定 AI 广泛扩散，且研究者把它用在今天有用的每一步上。

领域间差异大多由两个因素解释。第一是体力工作：若无物理集成，AI 无法接手。在农业科学、生物医学科学、化学与材料科学等实验室与野外科学中，38—41% 的研究者时间花在体力步骤上，而领域中位数为 4%。仅体力份额一项就解释了 AI 份额差异的约三分之一。第二是认知工作内部 AI 能力分数的分布。艺术与历史花在体力步骤上的时间很少（分别为 10% 与 4%），但其认知步骤的 AI 能力分数低，或许因为质性与诠释性工作较不适合强化学习。相反，计算机科学与统计学分数高、AI 份额大，由数据分析驱动——这是各领域中 AI 能力分数最高的一类工作。

在 Claude 上使用比值更高的领域，AI 份额往往也更大（图 14）。AI 份额的计算完全不用 Claude 使用数据，因此这一关系进一步佐证「AI 使用紧跟理论 AI 能力」。

![各领域的 Claude 使用与 AI 释放的研究时间。观测到的 Claude 使用量与各领域 AI 份额之间的相关性。每个领域是一个点，大小按研究者人数。纵轴为该领域在 Claude 上的使用比值（对数刻度），横轴为按当前能力估计可由 AI 完成的人类研究时间份额。](../../media/10af362ae7a5.webp)

<em>Figure 14：<b>各领域的 Claude 使用与 AI 释放的研究时间。</b>观测到的 Claude 使用量与各领域 AI 份额之间的相关性。每个领域是一个点，大小按研究者人数。纵轴为该领域在 Claude 上的使用比值（对数刻度），横轴为按当前能力估计可由 AI 完成的人类研究时间份额。</em>

### 情景 2 与 3：更高的自动化

在这两个更偏推测、且高度依赖对 AI 覆盖范围与成本之假设的情景里，更高的自动化急剧抬升 AI 份额与加速倍数，也拉大了领域间差距。

在情景 2（75% 非体力步骤可由 AI 完成）中，加速在计算机科学约达 8x，统计学与图书馆及信息科学约 7x，经济学 6x。多数其他社会科学、数学、物理与天文学达 4—5x，而台架科学与医学科学约 2—3x。台架科学与艺术人文学科获益最少，原因却不同：台架科学大量工作是体力性的，仍须研究者完成；艺术人文学科工作多为认知性，但 AI 能力分数低，故被自动化的步骤寥寥。自动化步骤占计算机科学非体力研究者时间的 82%，在艺术中仅占 28%。历史、人类学与艺术的加速约为 2x 或更低。

在情景 3 中，艺术与人文学科反超，台架科学仍受掣肘。一旦 AI 自动化全部非体力步骤，低 AI 能力分数不再限制认知工作，AI 在许多领域几乎能接手全部研究工作（图 13 左图）。在这一推测性情景里，体力任务很少的领域——包括统计学、计算机科学、经济学、数学、心理学，以及多数社会科学与艺术人文学科——达到约 15—16x。生物学、化学、材料科学、农业科学、生物医学科学等有大量实验室或野外工作的领域只达 3—4x。若无自动化实验室，其占研究者时间约 40% 的体力步骤仍是瓶颈。

这些情景给出两条教益。第一，物理瓶颈依旧强有力：AI 不经物理集成便无法执行的步骤，会逐渐主导研究者时间与预算，给加速设上限。第二，在没有此类瓶颈之处，异常高的进展速度成为可能，AI 成本便成了限制。按我们的假设，一项被 AI 完全自动化的任务，成本仍约为研究者亲自执行的十六分之一，因此加速趋近约 16x 便止步于此。AI 成本降低会按比例抬高这一上限，例如成本减半就会让进展速度翻倍。若成本大幅下降，包括对 AI 较晚才自动化的更难任务也下降，那些没有物理瓶颈的领域可能远超这些估计。

这些计算有重要局限，且利弊两端都有。我们不考虑领域层面而非研究团队层面的约束，例如大型强子对撞机这类设施上能跑的实验就那么多。我们也只计研究者与 AI 的时间成本，不计实验的机器或耗材成本，而这在健康、物理与生命科学中可能相当可观。我们同样不考虑用仿真替代物理实验，那或可缓解某些领域的瓶颈。最后，我们不考虑想法的质量。若 AI 找出成功率更高的更好假设，研究可进一步加速；若研究品味仍为人类独有，加速则会更慢。

### 研究者的预期

上述情景刻画了一个可能性区间。研究者自身的预期，能提供一份扎根于专长的独特指引。为收集其观点，我们对生命与健康科学研究者的调查询问：对研究工作的不同类别，他们认为 AI 独立工作何时能比肩本领域最优秀的研究者（图 15）。受访者的近期预期很高：过半预期 AI 到 2027 年在数据分析上比肩顶级研究者，38% 认为 AI 已达到该水平。到 2030 年，94% 预期 AI 将在数据分析上比肩最优秀研究者，写作 89%，构思与数据收集各 72%。对构思与数据收集的预期较低，与如今 Claude 在这些任务上使用较少一致。

对无人在环的端到端 AI 研究，预期更保守，但研究者仍预期会有显著进展。约 40% 的受访者预期 AI 到 2030 年能完成完整研究项目，到 2035 年约 64%，不过 16% 认为永远不会发生。对 AI 自主产出科学突破的预期更为谨慎，约半数研究者认为这要到 2035 年之后才会发生、或根本不会。总体上，许多研究者预期未来十年出现高度自动化，与我们的「更高自动化」情景大体一致。这些预期兑现得多快、到什么程度，不仅取决于 AI 作为软件技术的进展，也取决于为克服物理障碍而建设自动化实验室的努力。

把过往调查证据与实际结果对照可见，AI 进展常被大幅低估（Rosenberg 等 2026）。例如 2022 年年中的一项调查中，领域专家对 AI 在国际数学奥林匹克达到金牌水平的中位估计是 2030 年，超级预测者是 2035 年（Karger 等 2023）。AI 在 2025 年达成这一里程碑，比那些预测早了约五到十年。虽然预测者系统性地低估了 AI 能力进展，但也有少数例外，主要在需要在物理世界执行的领域，如生物学中 AI 辅助的实验室任务。

![研究者预期 AI 何时比肩本领域最优秀研究者。结果来自我们自己的调查。上四行对应研究者预期 AI 独立工作在不同任务类别上何时比肩本领域最优秀研究者；下两行对应研究者预期 AI 在无人类科学家参与的情况下，何时能「从问题走到发现」、以及产出「本领域视为重大进展的发现」。](../../media/62130f425ff8.webp)

<em>Figure 15：<b>研究者预期 AI 何时比肩本领域最优秀研究者。</b>结果来自我们自己的调查。上四行对应研究者预期 AI 独立工作在不同任务类别上何时比肩本领域最优秀研究者；下两行对应研究者预期 AI 在无人类科学家参与的情况下，何时能「从问题走到发现」、以及产出「本领域视为重大进展的发现」。</em>

## 讨论

若 AI 有助于加快科学发现，它能抬升生活水准、加快疾病治疗进展。我们的估计显示潜在收益可观。但 AI 研究能力的进步不会自动转化为快速进展；要实现这种加速，还取决于我们如何应对若干约束。

第一，采用可能大幅滞后于能力。新技术的扩散通常缓慢（Comin 与 Hobijn 2010），而生产率收益往往要等组织围绕技术重构之后才显现（David 1990；Brynjolfsson、Rock 与 Syverson 2021）。个体学习过程、组织或系统层面的摩擦、以及 AI 获取或基础设施方面的约束，都可能拖慢采用。

第二，研究可能继续面对 AI 无法消除的瓶颈。物理实验昂贵又缓慢，即便 AI 极强，也能大幅限制进展；上述情景中的台架科学尤其如此。选什么来研究可能是另一处瓶颈：研究问题在很大程度上决定一个研究项目的价值，而 AI 生成好问题的能力仍不明朗。若构思是瓶颈，即便回答某个给定问题变得便宜得多，它也会限制加速。反过来，若 AI 在提出高质量假设上胜过人类，加速可能更可观，尤其在检验假设成本高昂的领域。

第三，AI 赋能的研究可能抬高研究产出的数量或质量，对科学含义不同。新论文激增可能更快推进一个领域，却也可能压垮科学家吸收或核验结果的能力。另一方面，从显微镜、望远镜到统计软件，新技术历来提升了科学洞察的质量；AI 同样可让更全面的分析与更有野心的项目变得可行。而随着论文更易产出，研究共同体或越来越奖励格外新颖或高质量的工作。更高效的研究究竟带来更多数量还是更高质量，取决于研究者的选择，以及期刊、资助方与机构设定的激励。

第四，研究的组织方式可能以难以预见的方式改变。随着 AI 更强、更自主，AI 系统可能在核验、评审与传播重要成果上挑大梁，从而缓解上文讨论的吸收难题。更远的未来，AI 研究智能体甚至可能借助机器人与自动化实验室，在独立于人类的大型共同体中自行推进科学前沿。这类自主 AI 研究会引出问题：人类如何跟踪新知识、能否理解它、以及它是如何被生成的。

第五，更自主的 AI 系统可能加大「确保 AI 驱动的研究与人类目标保持一致」的难度。随着 AI 智能体变得更强大、更有创造力，让人类参与关键研究决策（追哪些问题、怎么追）可能对安全与人类福祉很重要。发现本身、或研究的副产品也可能带有风险，尤其在生物学中——加速医学进展的同一批能力，也可能产出危险的知识或材料。在这种情形下，研究过程中刻意设置检查点或许是应当的，这要求我们为降低风险而接受更慢的进展。

$6b

## 附录

[可在此获取](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)。

## 参考文献

Ahmadpoor, Mohammad and Benjamin F. Jones, “Decoding Team and Individual Impact in Science and Invention,” <i>Proceedings of the National Academy of Sciences</i>, 2019, 116 (28), 13885–13890.

Alamos, Cristian and Lukas Althoff, “SciNet: The Anatomy of Science,” dataset, 2026. [https://www.anatomyofscience.com/](https://www.anatomyofscience.com/)

Amodei, Dario, “Machines of Loving Grace: How AI Could Transform the World for the Better,” essay, October 2024. [https://darioamodei.com/essay/machines-of-loving-grace](https://darioamodei.com/essay/machines-of-loving-grace)

Anthropic, “Learning More about Claude’s Mathematical Capabilities,” research post, August 10, 2026a. [https://www.anthropic.com/research/riemann-zeta](https://www.anthropic.com/research/riemann-zeta)

Anthropic, “Formalizing Fermat’s Last Theorem,” research post, September 4, 2026b. [https://www.anthropic.com/research/formalizing-fermats-last-theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)

Appel, Ruth et al., “Anthropic Economic Index Report: Economic Primitives,” research post, January 15, 2026. [https://www.anthropic.com/research/anthropic-economic-index-january-2026-report](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)

Brynjolfsson, Erik, Daniel Rock, and Chad Syverson, “The Productivity J-Curve: How Intangibles Complement General Purpose Technologies,” <i>American Economic Journal: Macroeconomics</i>, 2021, 13 (1), 333–372.

Bush, Vannevar, <i>Science, the Endless Frontier: A Report to the President</i>, Washington, DC: United States Government Printing Office, 1945.

Codreanu, Mihai et al., “AI in Science: Early Insights,” arXiv preprint arXiv:2609.28504, 2026. [https://arxiv.org/abs/2609.28504](https://arxiv.org/abs/2609.28504)

Comin, Diego and Bart Hobijn, “An Exploration of Technology Diffusion,” <i>American Economic Review</i>, 2010, 100 (5), 2031–2059.

David, Paul A., “The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox,” <i>American Economic Review</i>, 1990, 80 (2), 355–361.

Eloundou, Tyna et al., “GPTs Are GPTs: Labor Market Impact Potential of LLMs,” <i>Science</i>, 2024, 384 (6702), 1306–1308.

Guo, Daya et al., “DeepSeek-R1 Incentivizes Reasoning in LLMs through Reinforcement Learning,” <i>Nature</i>, 2025, 645 (8081), 633–638.

Hao, Qianyue et al., “Artificial Intelligence Tools Expand Scientists’ Impact but Contract Science’s Focus,” <i>Nature</i>, 2026, 649 (8099), 1237–1243.

Jones, Benjamin F., “Artificial Intelligence in Research and Development,” in Ajay Agrawal, Erik Brynjolfsson, and Anton Korinek, eds., <i>The Economics of Transformative AI</i>, Chicago: University of Chicago Press, 2026, 37–61.

Jumper, John et al., “Highly Accurate Protein Structure Prediction with AlphaFold,” <i>Nature</i>, 2021, 596 (7873), 583–589.

Karger, Ezra et al., “Forecasting Existential Risks: Evidence from a Long-Run Forecasting Tournament,” Forecasting Research Institute Working Paper 1, 2023. [https://forecastingresearch.org/research/existential-risk-persuasion-tournament](https://forecastingresearch.org/research/existential-risk-persuasion-tournament)

Kobak, Dmitry et al., “Delving into LLM-Assisted Writing in Biomedical Publications through Excess Vocabulary,” <i>Science Advances</i>, 2025, 11 (27), eadt3813.

Lambert, Nathan et al., “Tülu 3: Pushing Frontiers in Open Language Model Post-Training,” arXiv preprint arXiv:2411.15124, 2024. [https://arxiv.org/abs/2411.15124](https://arxiv.org/abs/2411.15124)

Liang, Weixin et al., “Quantifying Large Language Model Usage in Scientific Papers,” <i>Nature Human Behaviour</i>, 2025, 9 (12), 2599–2609.

Liu, Yinhong et al., “Aligning with Human Judgement: The Role of Pairwise Preference in Large Language Model Evaluators,” in <i>Proceedings of the First Conference on Language Modeling (COLM)</i>, 2024.

Mantiuk, Rafał K., Anna Tomaszewska, and Radosław Mantiuk, “Comparison of Four Subjective Methods for Image Quality Assessment,” <i>Computer Graphics Forum</i>, 2012, 31 (8), 2478–2491.

Massenkoff, Maxim et al., “Anthropic Economic Index Report: Cadences,” research post, June 26, 2026. [https://www.anthropic.com/research/economic-index-june-2026-report](https://www.anthropic.com/research/economic-index-june-2026-report)

Merchant, Amil et al., “Scaling Deep Learning for Materials Discovery,” <i>Nature</i>, 2023, 624 (7990), 80–85.

OpenAI, “An OpenAI Model Has Disproved a Central Conjecture in Discrete Geometry,” research post, May 20, 2026a. [https://openai.com/index/model-disproves-discrete-geometry-conjecture/](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)

OpenAI, “On the Navier–Stokes Millennium Prize Problem,” research post, September 8, 2026b. [https://openai.com/index/navier-stokes-solution/](https://openai.com/index/navier-stokes-solution/)

Parshall, Daniel and Andrea Lopez-Luzuriaga, “Measuring AI’s Economic Reach: A Multi-Dimensional Task Taxonomy,” George Washington University Center for Economic Research Working Paper 2026-005, 2026. [https://www2.gwu.edu/~forcpgm/2026-005.pdf](https://www2.gwu.edu/~forcpgm/2026-005.pdf)

Robinson-Garcia, Nicolas et al., “Meta-Research: Task Specialization Across Research Careers,” <i>eLife</i>, 2020, 9, e60586.

Rosenberg, Josh et al., “How Accurate Have AI Progress Forecasts Been So Far?” research post, Forecasting Research Institute, September 22, 2026. [https://forecastingresearch.org/research/ai-progress-accuracy-update](https://forecastingresearch.org/research/ai-progress-accuracy-update)

Schneider, Sandra L. et al., “2018 FDP Faculty Workload Survey: Report of Primary Findings,” Federal Demonstration Partnership, 2020. [https://thefdp.org/wp-content/uploads/FDP-FWS-2018-Primary-Report.pdf](https://thefdp.org/wp-content/uploads/FDP-FWS-2018-Primary-Report.pdf)

Shah, Nihar B. et al., “When Is It Better to Compare than to Score?” arXiv preprint arXiv:1406.6618, 2014. [https://arxiv.org/abs/1406.6618](https://arxiv.org/abs/1406.6618)

Tomei, Philip Moreira and Bouke Klein Teeselink, “What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning,” arXiv preprint arXiv:2605.02598, 2026. [https://arxiv.org/abs/2605.02598](https://arxiv.org/abs/2605.02598)

Tsoukalas, George et al., “Advancing Mathematics Research with AI-Driven Formal Proof Search,” <i>Science</i>, 2026, 394 (6820), 234–239.

Varadi, Mihaly et al., “AlphaFold Protein Structure Database in 2024: Providing Structure Coverage for over 214 Million Protein Sequences,” <i>Nucleic Acids Research</i>, 2024, 52 (D1), D368–D375.

Wang, Hanchen et al., “Scientific Discovery in the Age of Artificial Intelligence,” <i>Nature</i>, 2023, 620 (7972), 47–60.
---

## 注释

<sup>1</sup>计算各领域全球研究者人数时，我们排除了 Claude 尚未可用的国家。

<sup>2</sup>研究者人数取自 SciNet。该度量的细节见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)。

<sup>3</sup>会话记录按所从事的研究而非所用工具归入领域，因此其他计算科学中的编程工作不计入计算机科学。

<sup>4</sup>子领域层面的使用份额估计不如领域层面精确，对会话量较低的子领域尤其如此，因为抽样波动与分类噪声更大。因此我们关注宽泛规律，而非某个低会话量子领域的具体位置。

<sup>5</sup>虽然我们的分析聚焦研究任务，但教学、服务与行政等非研究任务可能占据研究者时间预算的可观份额。不过我们的科学使用分类器有意把本科教学放在一边，且不选取那些不直接服务于某项研究或课题的行政与例行工作。此外，样本并不限于学术岗位上的科学家，而他们自然承担更多教学与服务工作。因此我们把这些工作流中的 AI 使用留待未来研究。

<sup>6</sup>就单项任务而言，起草稿件在 Claude（18.6%）与 Claude Code（11.1%）上都是最频繁的。在 Claude 上，其次频繁的是文献综述与综合（6.8%）以及回应同行评审意见（6.7%）；在 Claude Code 上则是设计、构建与打磨成果物（4.8%）以及数据与结果可视化（4.6%）。

<sup>7</sup>受访者从 Anthropic「AI for Science」及相关资助项目的申请者中招募，隶属美国与加拿大的研究机构。由于他们申请的是 AI 研究额度，很可能比典型科学家更密集地使用 AI。细节见[附录](https://assets.claude.com/fafb3d4237f9b53fe114fef4fb5109b9cf5b5e60.pdf)。

<sup>8</sup>Claude Science 上所执行任务的差异，部分可能反映使用者是谁。任何付费用户都能使用 Claude Science，但采用者大概率是需求更专门或更高的人。因此我们把产品间的差异描述为使用模式。

<sup>9</sup>为识别每次 Claude 会话的成果物，我们使用[既有工作](https://www.anthropic.com/research/economic-index-june-2026-report)（Massenkoff 等 2026）中提出的分类器。该分类器找出交流中 Claude 产出的最突出成果。我们把更细粒度的回答归为两类：文字类成果物与技术类成果物。文字类主要包括文档、报告、学术论文或演示文稿；技术类主要包括软件输出，如脚本、代码修复、数据与图表。不属这两类的成果物包括分析或摘要、解释或建议。
---

## 致谢

Cristian Alamos、Bailey Bova、Tom Chivers、Lauren Cottrell、Eleanor Dorfman、Adam Farina、Deep Ganguli、Rebecca Hiscott、Chad Jones、Anneke Jong、Aisling Keenan、Anton Korinek、Eva Lyubich、Paruul Maheshwary、Miles McCain、Teddy McGuire、Ankur Rathi、Santi Ruiz、Szymon Sacher、David Saunders、Monika Tuchowska、Nick Turner、Heather Whitney、Kim Withee、Jack Clark。

## 引用

```
@techreport{hermle2026AIScience,
  author = {Hermle, Johannes and Jones, Benjamin and Althoff, Lukas and Heller, Ryan and Lyttelton, Thomas and Stein, Carolyn and Wilmers, Nathan and Massenkoff, Maxim and McCrory, Peter},
  title = {{AI} for scientific discovery: How researchers use {Claude}},
  institution = {The Anthropic Institute},
  type = {Technical Report},
  year = {2026},
  month = nov,
  url = {https://www.anthropic.com/research/how-researchers-use-claude}
}
```
