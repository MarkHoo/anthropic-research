---
title: "AI 辅助如何影响编程技能的形成"
lang: zh
source: "https://www.anthropic.com/research/AI-assistance-coding-skills"
published: 2026-01-29
updated: 2026-11-18T17:12:33.285Z
categories: ["alignment", "societal-impacts"]
tags: ["Coding", "Education", "How people use AI", "Productivity", "Labor market"]
---

# AI 辅助如何影响编程技能的形成

> 发布时间：2026-01-29 ｜ 分类：对齐、社会影响

**摘要：** 在一项随机对照试验中，我们考察了软件开发者在有、无 AI 辅助时掌握一项新技能的速度，以及使用 AI 是否让他们更不容易理解自己刚写下的代码。

> 原文：[https://www.anthropic.com/research/AI-assistance-coding-skills](https://www.anthropic.com/research/AI-assistance-coding-skills)

研究表明，AI 能帮助人们更快完成[工作中的某些部分](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4945566)。在一项对 [Claude.ai](http://claude.ai) 数据的观察性[研究](https://www.anthropic.com/research/estimating-productivity-gains)中，我们发现 AI 可让部分任务提速 80%。但生产率的提升是否伴随代价？其他研究显示，人们使用 AI 辅助时会变得[对工作投入更少](https://www.nature.com/articles/s41598-025-98385-2)，并[减少](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf)投入其中的精力——换句话说，把思考外包给 AI。

目前尚不清楚这种认知外包是否会阻碍人们在工作中成长技能，或——就编程而言——理解自己正在构建的系统。我们最新的研究是一项以软件开发者为参与者的随机对照试验，考察工作中使用 AI 的这一潜在代价。

这个问题影响广泛——涉及如何设计有助于学习的 AI 产品、工作场所该如何制定 AI 政策，以及更广泛的社会韧性等。我们聚焦编程，这是 AI 工具迅速成为标配的领域。在这里，AI 制造了一种潜在张力：随着编程日益自动化、工作提速，人类仍需要技能去发现错误、引导输出，并最终为部署在高风险环境中的 AI 提供监督。AI 是否提供了一条<i>同时</i>通向技能成长与效率提升的捷径？还是说，AI 辅助带来的生产率提升反而损害了技能形成？

在随机对照试验中，我们考察了两点：1) 软件开发者在有、无 AI 辅助时掌握一项新技能（这里是一个 Python 库）的速度；2) 使用 AI 是否让他们更不容易理解自己刚写下的代码。

我们发现，使用 AI 辅助导致掌握程度出现统计上显著的下降。在一场覆盖几分钟前刚用过的小测中，AI 组比手写代码组低 17%，相当于近两个等级分。使用 AI 略微加快了任务，但未达到统计显著阈值。

重要的是，使用 AI 辅助并不必然导致低分。<i>如何</i>使用 AI，影响了人们保留多少信息。掌握程度更强的参与者，不只是用 AI 生成代码，还在过程中借它建立理解——或提出追问、要求解释，或在独立编码时抛出概念性问题。

## 研究设计

我们招募了 52 名（多为初级）软件工程师，每人每周至少使用一次 Python、且持续一年以上。我们也确保他们至少对 AI 编程辅助有一定了解，并且不熟悉我们任务所基于的 Python 库 Trio。

研究分三部分：热身；主任务——用 Trio 编写两个不同功能（需要理解异步编程相关概念，这项技能通常在职业环境中习得）；以及一场小测。我们告知参与者任务后会有小测，但鼓励他们尽可能快地完成。

我们把编程任务设计成模拟一个人通过自学教程学习新工具的情形。每位参与者拿到问题描述、起始代码，以及解题所需 Trio 概念的简要说明。我们使用一个在线编程平台，侧栏带有 AI 助手，可访问参与者的代码，且被要求时可随时产出正确代码。<sup>1</sup>

![Diagram titled “Study design,” showing a four-stage sequence with arrows between stages, for a treatment group and a control group: a 10-minute warm-up coding task, a 35-minute trio task, a 25-minute post-task quiz, and a 5-minute post-task survey. The treatment group has no AI in any stage except the trio task, where it has AI assistance. The control group has no AI in any stage.](../../media/30aed63f4b6f.webp)

### 评估设计

在评估设计中，我们借鉴[计算机科学教育领域的研究](https://ieeexplore.ieee.org/document/9962584)，找出常用于评估编程技能掌握程度的四类题目：

- <b>调试</b>：识别并诊断代码中错误的能力。这项技能对于察觉 AI 生成代码有误、并理解其为何失败至关重要。
- <b>代码阅读</b>：阅读并理解代码作用的能力。这项技能让人类能在部署前理解并核验 AI 编写的代码。
- <b>代码编写：</b>写出或选出正确编码方法的能力。随着 AI 编程工具进一步融入，诸如记住函数语法这类低层代码编写，其重要性会低于高层系统设计。
- <b>概念</b>：理解工具与库背后核心原理的能力。概念性理解对于判断 AI 生成代码是否采用了符合库设计意图的恰当软件设计模式至关重要。

我们的评估最侧重调试、代码阅读和概念题，因为我们认为这些对监督越来越可能由 AI 生成的代码最为重要。

## 结果

平均而言，AI 组完成得快约两分钟，但差异不具统计显著性。然而测验分数存在显著差异：AI 组小测平均 50%，手写代码组为 67%——相当于近两个等级分（Cohen 的 <i>d</i>=0.738，<i>p</i>=0.01）。两组分数差距最大的是调试题，这提示：若 AI 阻碍编程能力发展，「理解代码何时出错、为何失败」可能是尤其值得担忧的一块。

![Two-part figure titled “How AI assistance impacts coding speed and skill formation.”  Left, two dot-and-error-bar charts compare the AI and No AI groups. Task time is similar: about 23 minutes with AI versus about 25 without (p = 0.391), with overlapping error bars. Quiz score is lower with AI: about 50% versus about 65% without (p = 0.010, marked significant).  Right, a scatter plot titled “Modes of AI usage” plots skills quiz score (%) against completion time (minutes) for six ways of using AI, split into two groups. High skill development interactions: generation-then-comprehension (24 min, 86%), hybrid code-explanation (24 min, 68%), and conceptual inquiry (22 min, 65%). Low skill development interactions: AI delegation (19.5 min, 39%), progressive AI reliance (22 min, 35%), and iterative AI debugging (31 min, 24%).](../../media/b70b7210ae76.webp)

### 质性分析：AI 交互模式

我们尤其想理解参与者<i>如何 </i>完成我们设计的任务。质性分析中，我们人工标注录屏，识别参与者花多少时间组织查询、问了哪类问题、犯了哪类错误，以及花多少时间主动编码。

一个出人意料的结果是参与者与 AI 助手交互所花的时间。有些人用最多 11 分钟（占总时长的 30%）组织多达 15 条查询。这有助于解释为何平均而言使用 AI 的参与者完成得更快，尽管生产率提升并不显著。我们预计，在重复性或熟悉的任务上，AI 更可能显著提升生产率。

不出所料，无 AI 组遇到的错误更多，包括语法错误和 Trio 概念错误，后者直接对应评估中考察的主题。我们的假设是：遇到更多 Trio 错误的参与者（即对照组）可能通过独立解决这些错误提升了调试能力。

随后我们按参与者与 AI 交互的方式分组，识别出导致不同完成时间与学习结果的鲜明模式。

<b>低分交互模式</b>：低分模式普遍重度依赖 AI，或是靠它生成代码，或是靠它调试。该组小测平均分低于 40%。他们独立思考更少、认知外包更多。我们进一步细分为：

- <b>AI 全权代劳</b>（<i>n</i>=4）：这组完全依赖 AI 写代码、完成任务。他们完成得最快，过程中几乎没有遇到错误。
- <b>渐进式依赖 AI</b>（<i>n</i>=4）：这组起初只问一两个问题，最终把所有代码编写都交给 AI 助手。他们小测表现差，主要因为第二个任务涉及的概念一个都没掌握。
- <b>迭代式 AI 调试</b>（<i>n</i>=4）：这组依赖 AI 调试或核验代码。他们问的问题更多，但靠助手来解决问题，而非澄清自己的理解。结果得分很差，完成两个任务也更慢。

<b>高分交互模式：</b>我们把平均小测得分 65% 及以上的行为视为高分模式。这些簇中的参与者既用 AI 生成代码，也用它提概念性问题。

- <b>先生成后理解</b>（<i>n</i>=2）：这组先生成代码，再手动复制或粘贴到自己的工作中。代码生成后，他们向 AI 助手追问以加深理解。这些参与者用 AI 时并不特别快，但小测显示出更高理解水平。有意思的是，这种做法看起来几乎和 AI 全权代劳组一样，区别只在于他们用 AI 来核查自己的理解。
- <b>混合式代码—解释</b>（<i>n</i>=3）：这组组织混合查询，既要求生成代码，也要求解释所生成的代码。阅读并理解自己索要的解释更花时间，但有助于理解。
- <b>概念性追问</b>（<i>n</i>=7）：这组只提概念性问题，依靠提升后的理解来完成任务。虽然这组遇到很多错误，但也独立解决了它们。平均而言，该模式在高分模式中最快，整体仅次于 AI 全权代劳，排名第二。

我们的质性分析并未在交互模式与学习结果之间建立因果联系，但它确实指出了与不同学习结果相关联的行为。

## 结论

结果表明，把 AI 激进地引入工作场所、尤其是软件工程领域，是伴随代价的。研究强调，并非所有对 AI 的依赖都一样：我们在追求效率时与 AI 交互的方式，会影响我们学到多少。受时间限制与组织压力，初级开发者或其他从业者可能为尽快完成任务而依赖 AI，代价是技能成长——尤其是出问题时调试的能力。

尽管只是初步结果，它们仍为「企业转向更高比例的 AI 编写代码」提出了重要考量。如果初级工程师的技能成长一开始就因使用 AI 而受阻，生产率收益可能以「核验 AI 编写代码所需技能」为代价。管理者应有意识地思考如何规模化部署 AI 工具，并考虑那些能确保工程师在工作中持续学习的制度或刻意的设计选择——从而让他们能对自己构建的系统行使有意义的监督。

对软件工程或任何其他行业的新手而言，我们的研究可视为「借助 AI 工具进行有意识的技能培养」有价值的一小块证据。认知上的费力——乃至痛苦地卡住——很可能对形成精通至关重要。这也适用于个人如何选择与 AI 协作、以及选用哪些工具。主流 LLM 服务也提供学习模式（例如 [Claude Code 的 Learning 与 Explanatory](https://code.claude.com/docs/en/output-styles) 模式，或 [ChatGPT 学习模式](https://openai.com/index/chatgpt-study-mode/)），旨在促进理解。了解人们使用 AI 时如何学习，也能反过来指导我们如何设计 AI；AI 辅助应当让人类更高效地工作，<i>同时</i>发展新技能。

关于 AI 究竟[促进](https://arxiv.org/abs/2302.06590)还是[妨碍](https://arxiv.org/abs/2507.09089)编程生产率，此前研究结论不一。我们自己的[研究](https://www.anthropic.com/research/estimating-productivity-gains)发现，AI 可让部分工作任务所需时间减少 80%——这看起来似乎与本文结果相矛盾。但两项研究问的是不同问题、用的是不同方法：早前的观察性工作衡量的是参与者已具备相关技能的任务上的生产率，而本研究考察的是人们学习新东西时会发生什么。AI 有可能既加速成熟技能上的生产率，又妨碍新技能的习得，不过要理解这一关系仍需更多研究。

本研究只是揭开人机协作如何影响工作者体验的第一步。样本相对较小，且我们的评估测的是编程任务后不久的理解程度。即时小测表现能否预测更长期的技能发展，是本研究未解决的重要问题。仍有许多待解问题希望未来研究探讨，例如 AI 对编程以外任务的影响、该效应是否会随工程师熟练度提升而在纵向上消散，以及学习中 AI 辅助与人类辅助是否有别。

归根结底，要在 AI 存在的条件下兼顾技能成长，我们需要以更开阔的视角看待 AI 对工作者的影响。在 AI 增强的工作场所里，生产率收益重要，但支撑这些收益的专长的长期发展同样重要。

阅读[完整论文 ](https://arxiv.org/abs/2601.20245)了解详情。
---

## 注释

<sup>1</sup> 重要的是，这一设置不同于 Claude Code 这类智能体化编程产品；我们预计此类程序对技能成长的影响可能比本文结果更显著。
---

## 致谢

本项目由 Judy Hanwen Shen 与 Alex Tamkin 主导。本文的编辑支持由 Jake Eaton、Stuart Ritchie 和 Sarah Pollack 提供。

感谢 Ethan Perez、Miranda Zhang 和 Henry Sleight 通过 Anthropic Safety Fellows 项目使本研究成为可能。也感谢 Matthew Jörke、Juliette Woodrow、Sarah Wu、Elizabeth Childs、Roshni Sahoo、Nate Rush、Julian Michael 和 Rose Wang 在实验设计上给出的反馈。

## 引用

```
@misc{aiskillformation2026,
  author = {Shen, Judy Hanwen and Tamkin, Alex},
  title = {How AI Impacts Skill Formation},
  year = {2026},
  eprint = {2601.20245},
  archivePrefix = {arXiv},
  primaryClass = {cs.LG},
  eprinttype = {arxiv}
}
```
