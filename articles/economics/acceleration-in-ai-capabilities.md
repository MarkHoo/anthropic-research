---
title: "理解 AI 能力的加速"
lang: zh
source: "https://www.anthropic.com/research/acceleration-in-ai-capabilities"
published: 2026-12-10
updated: 2026-12-16T11:39:59.860Z
categories: ["economics"]
tags: ["Scaling laws", "Economic Futures", "Institute", "Benchmarks", "Discovery"]
---

# 理解 AI 能力的加速

> 发布时间：2026-12-10 ｜ 分类：经济学

**摘要：** 在什么情况下我们可以预期 AI 进步的加速会持续？如果持续，它可能会把世界带向何方？

> 原文：[https://www.anthropic.com/research/acceleration-in-ai-capabilities](https://www.anthropic.com/research/acceleration-in-ai-capabilities)

<em><i>Charles I. Jones、Johannes Hermle、Benjamin F. Jones、Anton Korinek、Christopher Tonetti、Peter McCrory</i></em>

<i>本文所表达的观点属于作者，不一定代表 Anthropic 或 Anthropic 研究所的观点。</i>

Demis Hassabis 最近认为，人类正处于“[奇点的山麓地带](https://demishassabis.substack.com/p/a-framework-for-frontier-ai-and-the-dawning-of-a-new-age)”——我们可能距离能匹配人类全部认知能力的 AI 系统只有几年之遥。Dario Amodei 最近也[警告](https://darioamodei.com/post/we-must-pace-the-frontier)说，类似地，“[AI 能力的]改进速度可能变得快得惊人”，至少在没有采取重大干预来“[控制前沿步伐](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)”的情况下。

这种说法捕捉了这样一个想法：世界正越来越接近所谓的“递归自我改进”（RSI），即 AI 模型自主构建自己的后继者。与这些说法一致，证据表明 Claude 正在越来越多地[加速 AI 研究](https://www.anthropic.com/institute/measuring-pace-of-ai-development)。[最新估计](https://anthropic.com/dec-2026-aird-risk-update)表明，AI 现在可能使 Anthropic 的整体能力进步速度翻倍。

在什么情况下我们可以预期 AI 进步的加速会持续？如果持续，它可能会把世界带向何方？为回答这些问题，我们使用一个最先进的 AI 与研发模型。

该模型包含影响 AI 能力演化的四个渠道：

- <b>研究投入：</b>推动 AI 能力前进的关键投入是研究人员和计算资源（“算力”）的数量。然而在任何给定时刻，这些投入都可能遭遇收益递减，这意味着把它们翻倍带来的 AI 进步不到翻倍。
- <b>想法越来越难找：</b>一般而言，进步往往[随时间变得更难](https://web.stanford.edu/~chadj/IdeaPF.pdf)，因为最容易的果实先被摘走。我们的模型允许这一点对 AI 同样成立。
- <b>自动化：</b>前沿 AI 模型随时间改进，并接管越来越多此前由人类研究员承担的 AI 研究任务。这是 AI 发展的关键正反馈循环：随着 AI 模型变得更强，它们承担更多构建更好 AI 的工作。
- <b>薄弱环节：</b>研究任务是异质的。有些，如编程和数学，已被证明相对容易改进。但在其他任务上取得进展可能更难，比如那些涉及“研究品味”（即对哪些新想法有前景的良好判断）的任务。AI 进步的整体速度最终受“最薄弱环节”限制，即最难改进的那项研究任务。

在我们的模型中，AI 进步加速的程度取决于这些力量的相对强弱。来自 AI 自动化的反馈，被研究投入的收益递减和薄弱环节所削弱。关键问题是，这种被削弱的反馈是否强到足以抵消想法越来越难找的影响。

为回答这个问题，我们结合使用测量和情景分析。我们的关键结果指标是 Anthropic Epoch 能力指数（AECI），这是我们版本的、最初由非营利 AI 研究机构 [Epoch AI](https://epoch.ai/eci?view=graph&amp;tab=release-date) 开发的指数。对于尚无法精确定量的渠道，我们探索一系列合理的参数值。

我们所有的数字都不确定，如下文所述，我们的模型可能在诸多方面出错。但在研究了广泛潜在情景后，我们找到了提示性证据，表明人类确实可能处于 AI 能力急剧加速的山麓地带。一个“[数据中心里的天才之国](https://darioamodei.com/essay/machines-of-loving-grace)”可能很快到来，也许比本模型许多作者最初预期的要早得多。

下图展示了我们模型的三组可能结果，都与过去的数据一致。第一组<i>恒定算力弹性</i>，展示 108 个情景，假设算力在 AI 研究支出中占稳定份额。第二组<i>上升的算力弹性</i>，展示另外 108 个情景，其中算力随时间变得更重要。第三组<i>不均衡进步</i>，展示三个情景，其中 AI 研究受最难改进任务的拖累。

![AI 能力的未来路径。图表显示一种 AI 能力度量，即 Anthropic 版本的 Epoch 能力指数（AECI）。从 2024 年到 2026 年底的黑色“点”是从 Opus 3 到我们近期内部模型的 AECI 值。之后的路径是来自我们不同情景的模拟。粗蓝线和橙线是中位数，深色带覆盖每个日期案例的中间一半，完整范围由浅色带显示。此图忽略了 AECI 数据点本身的不确定性；论文考虑了这一点并包含额外的稳健性检验。](../../media/0b39e7ce5a13.webp)

<em><b>AI 能力的未来路径。</b><i>图表显示一种 AI 能力度量，即 Anthropic 版本的 Epoch 能力指数（AECI）。从 2024 年到 2026 年底的黑色“点”是从 Opus 3 到我们近期内部模型的 AECI 值。之后的路径是来自我们不同情景的模拟。粗蓝线和橙线是中位数，深色带覆盖每个日期案例的中间一半，完整范围由浅色带显示。此图忽略了 AECI 数据点本身的不确定性；论文考虑了这一点并包含额外的稳健性检验。</i></em>

在上图所示的 219 个情景中，AI 能力在未来两年比 2026 年进步更快。但各情景在人类多快、多突然地发展出远更强 AI 系统方面有所不同。多数情景的特征是 AECI 到 2028 年 12 月底超过 300，比当前前沿高出 110 多分。这种进步速度是我们过去两年所见步伐的两倍。

AECI 达到 300 意味着什么？有两种理解方式。首先，它至少和当今前沿高于 GPT-2（一个 2019 年、几乎只能勉强拼出几个连贯句子的模型）的差距一样大。其次，想想 AI 模型能以 50% 成功率完成的软件任务长度。历史上，每多 5 分，这个[时间跨度](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)就[大致翻倍](https://epoch.ai/data/eci-documentation/faq)。在 300 分时，它将从今天的大约[一周人类工作](https://metr.org/blog/2026-11-20-q4-2026-capability-update/#overview)，增长到 2028 年底左右的 100,000 年以上。这个数字显然远远超出当前基准的范围，几乎毫无意义。但这在某种意义上是重点：300 AECI 分对应一种智能水平，它可能在某种意义上甚至超过最优秀的人类专家，且难以理解。

$69[最近宣布](https://darioamodei.com/post/we-must-pace-the-frontier-part-2#voluntary-actions-taken-by-anthropic-towards-these-principles)，它已推迟其下一个前沿模型的预训练，这是公司为控制前沿步伐所采取的数项措施之一。

在这项研究的启发下，作者的主观猜测是：如果不进一步努力控制 AI 进步步伐，到 2028 年底——大约从现在起两年——AI 在多数认知任务上远远超过最优秀人类的机会大于一半。这不仅包括编程和数学，也包括生物学、医学、物理学、材料科学、芯片设计、机器人学、化学和经济学中的认知工作。在科学之外，模型可能在创造娱乐、为商业决策提供建议、管理我们的财务、帮助我们的心理健康，以及为每个人提供极其出色的个性化导师和生活教练方面达到超人水平。然而在坏人手中，同样的能力可能被用于网络攻击、设计生物武器、自主无人机攻击和社会操纵。确保社会实现 AI 的收益同时避免其危害，至关重要。

我们的分析建立在 Anthropic 已公开的数据之上，并加入日益增多的、使用此类数据研究 AI 进步步伐的文献之列。我们希望其他研究者检验我们的假设、质疑我们的结论，并帮助识别我们最有必要产出的进一步数据。

完整论文请[在此阅读](https://anthropic.com/research/working-papers/2026-04)。
