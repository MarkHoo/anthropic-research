---
title: "Anthropic 教育报告：大学生如何使用 Claude"
lang: zh
source: "https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude"
published: 2025-04-08
updated: 2026-12-01T13:27:44.421Z
categories: ["uncategorized"]
tags: ["Education", "How people use AI", "Privacy", "Claude apps"]
---

# Anthropic 教育报告：大学生如何使用 Claude

> 发布时间：2025-04-08 ｜ 分类：uncategorized

> 原文：[https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude](https://www.anthropic.com/research/anthropic-education-report-how-university-students-use-claude)

AI 系统已不只是专门的研究工具：它们成了日常学业伴侣。随着 AI 更深地融入教育环境，我们需要认真思考关于学习、考核与技能培养的重要问题。迄今，多数讨论依赖问卷与受控实验，而非关于学生在真实场景中如何自然把 AI 融入学业的直接证据。

为填补这一空白，我们开展了首批针对高等教育真实世界 AI 使用模式的大规模研究之一，分析 Claude.ai 上 100 万段匿名学生对话。

本教育报告的关键发现如下：

- STEM 学生是 Claude 等 AI 工具的早期采用者，其中计算机科学学生占比尤其高（占学生对话的 36.8%，而该专业仅占美国学位的 5.4%）。相比之下，商科、健康与人文学科学生的采用率相对其在校人数偏低。
- 我们识别出学生与 AI 交互的四种模式，各模式在数据中出现比例大致相当（各占对话的 23–29%）：直接解题、直接产出创建、协作解题、协作产出创建。
- 学生主要用 AI 系统进行创建（用信息学到新东西）与分析（拆解已知内容并识别关系），例如创建编程项目或分析法律概念。这对应[布卢姆分类法](https://www.researchgate.net/publication/235465787_A_Taxonomy_for_Learning_Teaching_and_Assessing_A_Revision_of_Bloom&#x27;s_Taxonomy_of_Educational_Objectives)中的高阶认知功能。由此引出如何确保学生不把关键认知任务卸载给 AI 系统的问题。

## 识别教育类 AI 使用

研究人们如何使用 AI 模型时，保护用户隐私至关重要。本项目我们使用 Claude Insights and Observations（简称“[Clio](https://www.anthropic.com/research/clio)”），这是我们的自动化分析工具，用于洞察人们如何使用 Claude。Clio 通过把用户对话提炼为高层使用摘要（如“排查代码”或“解释经济学概念”），实现自下而上地发现 AI 使用模式。Clio 采用多层自动化流程，从对话中移除用户私密信息；我们构建该流程时把层与层之间传递的信息量降到最低。我们在[此前这篇博客](https://www.anthropic.com/research/clio)中介绍了 Clio 的隐私优先设计。

我们用 Clio 分析了与高等教育邮箱地址关联的 Claude.ai 免费版与专业版账户中约 100 万段匿名<sup>1</sup>对话。<sup>2</sup> 随后按学生与学业相关性筛选（如对话是否涉及课程作业或学术研究），得到 574,740 段对话。<sup>3</sup> Clio 再对这些对话分组，得出汇总的教育相关洞察：不同学科如何分布；学生与 AI 的交互有何差异；以及学生把哪些类型的认知任务委派给 AI 系统。

## 学生用 AI 做什么？

我们发现学生主要用 Claude 创建与改进跨学科的教育内容（占对话的 39.3%）。这常包括设计练习题、修改论文或概括学术材料。学生也频繁用 Claude 为学业作业提供技术解释或解法（33.5%）——与 AI 一起调试并修正编程作业中的错误、实现编程算法与数据结构、解释或求解数学问题。其中部分使用可能属于作弊，我们在下文讨论。另有规模较小但仍可观的一部分学生用途是分析与可视化数据（11.0%）、支持研究设计与工具开发（6.5%）、创建技术图表（3.2%），以及跨语言翻译或校对内容（2.4%）。

下文按学科更详细地拆解常见请求。

![基于 Clio 在各学科内出现频次最高的 15 类请求，得出前四大学科的常见学生请求。](../../media/f03cc2b7a80d.webp)

<em>基于 Clio 在各学科内出现频次最高的 15 类请求，得出前四大学科的常见学生请求。</em>

## 各学科的 AI 使用情况

接下来我们考察哪些学科对 Claude 的使用<i>不成比例地</i>偏高。做法是把 Claude.ai 使用模式与美国授予的学士学位数量作比较。<sup>4</sup> Claude 使用最不成比例地集中的是计算机科学：尽管只占美国学士学位的 5.4%，计算机科学却占 Claude.ai 对话的 38.6%（这或许反映了 Claude 在编程方面的特长）。自然科学与数学在 Claude.ai 中的占比也相对学生人数偏高（15.2% 对 9.2%）。

反之，商科相关教育对话仅占 8.9%，而其学士学位占比达 18.6%，显示 Claude 使用不成比例地偏低。健康专业（5.5% 对 13.1%）与人文学科（6.4% 对 12.5%）相对这些学科的在读人数同样偏低。

这些模式表明，STEM 学生（尤其计算机科学）可能是把 Claude 用于学业的更早采用者，而商科、健康与人文学科学生把这些工具融入学业流程的速度可能更慢。这或许反映计算机科学社群对 Claude 的认知度更高，也反映 AI 系统对 STEM 学生所执行任务相对其他学科学生任务更为擅长。

![把与国家教育统计中心（[NCES)(https://nces.ed.gov/programs/digest/d23/tables/dt23_318.20.asp?current=yes)）学科领域相关的 Claude.ai 学生对话占比（灰色）与拥有对应专业的美国大学生占比（橙色）作比较。注意百分比加总不为 100%，因为部分对话被归入我们从分析中排除的 NCES“其他”类别。](../../media/69393ce7c06c.webp)

<em>把与国家教育统计中心（[NCES](https://nces.ed.gov/programs/digest/d23/tables/dt23_318.20.asp?current=yes)）学科领域相关的 Claude.ai 学生对话占比（灰色）与拥有对应专业的美国大学生占比（橙色）作比较。注意百分比加总不为 100%，因为部分对话被归入我们从分析中排除的 NCES“其他”类别。</em>

## 学生如何与 AI 交互

与 AI 交互的方式很多，它们对学习过程的影响各不相同。在分析学生如何与 AI 交互时，我们识别出四种不同的交互模式，并沿两条不同轴加以归类，如下图所示。

第一条轴是“交互模式”。它可以包含：<sup>5</sup>（1）<b>直接</b>式对话，用户希望尽快解决自己的问题；（2）<b>协作</b>式对话，用户主动寻求与模型展开对话以达成目标。第二条轴是交互的“期望结果”，可以包含：（1）<b>解题</b>，用户寻求问题的解答或解释；（2）<b>产出创建</b>，用户希望生成演示文稿或论文之类更长的产出。两条轴组合即得到下文呈现的四种模式。

![我们针对学生与 AI 对话的分类法，以及基于 Clio 所揭示话题的示例对话主题。](../../media/f961377d9b1f.webp)

<em>我们针对学生与 AI 对话的分类法，以及基于 Clio 所揭示话题的示例对话主题。</em>

这四种交互风格出现比例相近（各占对话的 23% 至 29%），显示学生对 AI 的用途之广。传统网络搜索通常只支持直接答案，AI 系统则支持远为多样的交互，随之带来新的教育机会。部分精选的正面学习例子包括：

- 解释并厘清哲学概念与理论
- 创建全面的化学教育资源与学习材料
- 为学业作业解释肌肉解剖学、生理学与功能概念

与此同时，AI 系统带来新挑战。一个常见问题是：“学生有多少在用 AI 作弊？”这很难回答，尤其因为我们并不知道 Claude 每段回答被使用的具体教育场景。例如，一段“直接解题”对话可能是在带回家考试中作弊……也可能是学生在练习题上核对自己的答案。“直接产出创建”对话可能是从零生成一篇论文……也可能是为进一步研究生成知识摘要。协作式对话是否构成作弊，也可能取决于具体课程政策。

话虽如此，近一半（约 47%）学生与 AI 的对话是“直接”式——即以最少的互动寻求答案或内容。尽管其中许多服务于正当的学习目的（如提出概念性问题或生成学习指南），我们也确实发现令人担忧的直接式对话例子，包括：

- 提供机器学习选择题的答案
- 提供英语语言测试题的直接答案
- 改写营销与商业文本以规避抄袭检测

这些引出关于学术诚信、批判性思维技能培养，以及如何最好地评估学生学习的重要问题。即便是协作式对话，学习结果也可能存疑。例如，<i> </i>“带讲解地解答概率与统计作业题”，也许在 AI 与学生之间有多轮对话，却仍把大量思考卸载给了 AI。我们将继续研究这些交互，努力更好辨别哪些有助于学习、能培养批判性思维。

## 特定学科的 AI 使用模式

不同学科的学生以不同方式与 AI 打交道：

- <b>自然科学与数学</b>类对话偏向解题，如“带逐步计算地求解特定概率题”和“带逐步讲解地求解学业作业或考试题”。
- <b>计算机科学</b>、<b>工程</b>与<b>自然科学与数学</b>更倾向协作式对话，而<b>人文学科、商科与健康 </b>在协作式与直接式之间的分布则更均衡。
- <b>教育学</b>对产出创建的偏好最强，占对话的 74.4%。不过这一使用可能源于我们筛选方法的瑕疵。其中许多对话涉及“创建全面的教学材料与教育资源”和“创建详细教案”，说明教师也在用 Claude 获取教学支持。教育学合计占全部对话的 3.8%。

这表明，把 AI 融入教育的做法若能因学科而异，很可能更有成效。我们的数据是识别各学科学生与 AI 交互差异的第一步。

![各 NCES 学科在交互风格上的对话分布。](../../media/8adbc6a8f4e7.webp)

<em>各 NCES 学科在交互风格上的对话分布。</em>

## 学生委派给 AI 的认知任务

我们还探究了学生如何把认知职责委派给 AI 系统。我们使用[布卢姆分类法](https://www.researchgate.net/publication/235465787_A_Taxonomy_for_Learning_Teaching_and_Assessing_A_Revision_of_Bloom&#x27;s_Taxonomy_of_Educational_Objectives)，<sup>6</sup> 这是教育学中用于把认知过程由简到繁分层的框架。该框架最初面向学生思维设计，我们把它改造用于分析 Claude 在与学生对话时的回答。

我们看到 AI 呈现出的布卢姆分类法各领域呈倒置模式：

- Claude 主要完成高阶认知功能，其中创建（39.8%）与分析（30.2%）是布卢姆分类法中最常见的操作。
- 低阶认知任务较少见：应用（10.9%）、理解（10.0%）、记忆（1.8%）。

这一分布也随交互风格而变化。不出所料，产出创建类任务（如生成学术文本摘要或论文反馈）涉及更多创建功能；解题类任务（如求解微积分题或解释编程基础）涉及更多分析功能。

AI 系统展现出这些技能，并不排除学生自己也参与这些技能——例如共同创作一个项目，或把 AI 生成的代码用于在另一情境中分析数据集——但确实指向学生把认知能力外包给 AI 的潜在隐忧。人们有理由担心 AI 系统可能成为学生的拐杖，抑制支撑高阶思维所需基础技能的发展。毕竟，倒立的金字塔是会翻倒的。

![依据布卢姆分类法，Claude 在与学生对话中展现的认知技能。技能描述取自[佛罗里达大学教学技术与培训中心)(https://citt.ufl.edu/resources/the-learning-process/designing-the-learning-experience/blooms-taxonomy/)。](../../media/bda8a63d16a8.webp)

<em>依据布卢姆分类法，Claude 在与学生对话中展现的认知技能。技能描述取自[佛罗里达大学教学技术与培训中心](https://citt.ufl.edu/resources/the-learning-process/designing-the-learning-experience/blooms-taxonomy/)。</em>

## 局限

我们的研究以真实世界数据为基础。就结论效度及其在教育情境中的应用而言，这带来诸多优势，但也附带可能限制结论适用范围的局限：

- 我们的数据集很可能捕获的是早期采用者，未必代表更广泛的学生群体；
- 目前尚不清楚 Claude 的使用相对于教育领域整体 AI 使用有多具代表性——许多学生使用 Claude.ai 之外的 AI 工具，意味着我们只呈现了其整体 AI 参与模式的局部视角；
- 对话分类很可能存在假阳性与假阴性。我们依赖与高等教育邮箱地址关联账户的对话：其中被分类器判定为与学生相关的部分，实际可能来自职员或教师。此外，另一些学生对话很可能发生在与非大学邮箱地址关联的账户上；
- 出于隐私考量，我们只分析单一 18 天留存窗口内的 Claude.ai 使用情况。随着学业负担在一年中起伏，学生的使用很可能随之变化；
- 我们只研究学生把哪些任务委派给 AI，不研究他们最终如何在学业中使用 AI 输出，也不研究这些对话是否切实支撑学习成果；
- 把学生与 AI 对话归入学科的做法，未必能充分捕捉 AI 使用模式可能显著不同的跨学科工作；
- 把布卢姆分类法用于 AI（而非学生）的认知过程并不完美。像“记忆”这类技能在 AI 系统语境下更难量化。

各机构关于教育中 AI 使用的政策差异极大，可能以我们在此数据集中无法衡量的方式显著影响所观察到的模式。

## 结论与展望

我们的分析为学生在真实世界何处、如何使用 AI 提供了一幅鸟瞰图。我们清楚，对 AI 影响教育的理解才刚刚开始。

在与学生和教育工作者交流中，我们看到 AI 能以非凡方式赋能学习。例如，AI 曾被用以支持[一位学生的核聚变反应堆项目](https://www.businessinsider.com/student-builds-nuclear-fusion-prototype-using-ai-glowing-plasma-orb-2024-9)，也被用来促进[课堂中师生之间更好的沟通](https://www.sciencedirect.com/science/article/abs/pii/S0360131524001970?via%3Dihub)。

但我们并不幻想这些初步发现能完全涵盖教育中正在发生的深刻变化。AI 正以各种方式让教育工作者的工作更艰难，本研究并未充分捕捉这些。当学生把高阶认知任务委派给 AI 系统，根本性问题随之而来：我们如何确保学生仍发展基础认知与元认知技能？在 AI 赋能的世界里，我们如何重新定义考核与防作弊政策？如果 AI 系统能近乎即时生成文采斐然的论文，或迅速解出需人耗费数小时的复杂问题，有意义的学习又该是什么样子？随着模型能力增长、AI 更深融入生活，从作业设计到考核方式，是否都会发生根本性转变？

这些发现为教育工作者、管理者与政策制定者之间关于如何确保 AI 深化而非削弱学习的持续讨论贡献了材料。进一步研究将帮助我们更好理解学生与教师双方如何使用 AI、与学习成果的关联，以及对教育未来的长期影响。

## Anthropic 的教育路径

除本教育报告外，我们还[与大学合作](https://www.anthropic.com/news/introducing-claude-for-education)以更好理解 AI 在教育中的角色。作为早期一步，我们正在试验一种“学习模式”，强调苏格拉底式方法与概念理解，而非直接给答案。我们期待与大学合作开展后续研究，更直接地研究 AI 对学习的影响。
---

## 注释

<sup>1</sup> 这些对话跨越 Claude.ai 上 18 天期间，以继续按我们的[隐私与留存政策](https://privacy.anthropic.com/en/articles/10023548-how-long-do-you-store-personal-data)管理数据。有关 Clio 如何保护隐私的更多信息，见我们的[研究博客](https://www.anthropic.com/research/clio)。

<sup>2</sup> 具体而言，我们把分析限于邮箱地址与全球高等教育机构相关联的账户，例如 .edu 与 .ac.uk 域名的邮箱。我们认识到并非所有教育邮箱地址都属于学生，因此随后把相关对话筛选为很可能针对学生课业的内容。

<sup>3</sup> Clio 用 Claude 以自动化方式筛选对话。本研究中，Clio 把对话筛选为“很可能是学生就学业、学校作业、学习、学习新概念、学术研究等寻求帮助”的那些。我们[此前关于 Clio 的论文](https://arxiv.org/abs/2412.13678)详述并验证了该筛选机制。

<sup>4</sup> 经由[国家教育统计中心（NCES）](https://nces.ed.gov/programs/digest/d23/tables/dt23_318.20.asp?current=yes)。

<sup>5</sup> 在实验中，我们使用“事务型（Transactional）”与“对话型（Dialogic）”术语对对话分类，因为我们发现这些术语最能精确捕捉 Clio 所揭示的自下而上交互模式。具体地，我们用 Clio 把每段对话归入：事务型解题、事务型产出创建、对话型解题、对话型产出创建之一；Clio 会获得每种交互模式对应的描述。为便于理解，本报告用“直接”与“协作”替代“事务型”与“对话型”。

<sup>6</sup> 具体地，我们使用[Anderson 与 Krathwohl（2001）对布卢姆分类法的修订](https://books.google.com/books/about/A_Taxonomy_for_Learning_Teaching_and_Ass.html?id=JPkXAQAAMAAJ&amp;source=kp_book_description)及其认知过程分类体系。
---

## 致谢

此外，我们感谢 Rose E. Wang、Laurence Holt、Michael Trucano、Ben Kornell、Patrick Methvin、Alexis Ross 与 Joseph Feller 提供的有益讨论与意见。

## 引用

```
@online{handa2025education,
author = {Kunal Handa and Drew Bent and Alex Tamkin and Miles McCain and Esin Durmus and Michael Stern and Mike Schiraldi and Saffron Huang and Stuart Ritchie and Steven Syverud and Kamya Jagadish and Margaret Vo and Matt Bell and Deep Ganguli},
title = {Anthropic Education Report: How University Students Use Claude},
date = {2025-04-08},
year = {2025},
url = {https://www.anthropic.com/news/anthropic-education-report-how-university-students-use-claude},
}
```
