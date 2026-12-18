---
title: "支持对人们使用Claude的方式进行独立研究"
lang: zh
source: "https://www.anthropic.com/research/enabling-independent-research"
published: 2026-08-26
updated: 2026-11-13T17:02:43.426Z
categories: ["societal-impacts"]
tags: ["How people use AI", "Research programs", "Privacy", "Transparency", "Partnerships", "Productivity"]
---

# 支持对人们使用Claude的方式进行独立研究

> 发布时间：2026-08-26 ｜ 分类：社会影响

**摘要：** 我们开展了一项试点项目，让外部研究人员能够访问综合的、现实世界的Claude使用数据。在本文中，我们将分享高层次的成果以及实施该试点项目所得到的启示。

> 原文：[https://www.anthropic.com/research/enabling-independent-research](https://www.anthropic.com/research/enabling-independent-research)

*今年早些时候，我们开展了一项试点项目，让外部研究人员能够访问综合的、实际使用的Claude使用数据。三个研究小组为我们的隐私保护分析工具Anthropic Insights设计了自己的研究；我们代表他们进行数据收集，然后他们自行进行独立分析。在这篇帖子中，我们分享了这些研究的高层次结果以及通过这项试点项目所获得的经验。我们还提供了一份**[兴趣表](https://docs.google.com/forms/d/e/1FAIpQLScujFA2mJXnLhrvE7wazD7drfHlfRmfnrjhMZRpeIFW_b6I7Q/viewform?usp=sharing&ouid=108982467493638405621)**，供未来可能希望与我们合作的研究人员填写。*

确保向变革性AI的过渡顺利进行，需要了解其对人类和社会的影响。目前，关于与AI实际互动的数据仅集中在少数实验室中。我们认为，如果能让更多数据广泛公开——供研究人员、政策制定者和普通公众使用，将会更好。

实验室外的研究人员有两种选择。他们可以参考实验室发布的分析结果，这些分析反映了实际使用情况，但往往解答的是实验室的问题而非他们自己的问题。或者他们可以使用公共数据集，按照自己的方式进行研究，但这种方式更偏向日常使用，可能无法反映大多数人的实际使用情况。这两种方式都不足以进行关于AI实际使用的独立研究。

今年春天，我们试点了一项计划，由三家外部研究机构通过[Anthropic Insights](https://www.anthropic.com/research/clio)（前称‘Clio’）设计和开展关于Claude使用数据的研究。这是我们团队用来分析数百万次Claude对话中的使用模式的隐私保护工具。我们希望未来能够扩大这项计划的范围，因此我们还对所有与第三方研究人员共享的数据进行了额外的隐私审计，以确认我们的隐私保护措施有效（详见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)）。

我们认为这是外部研究人员首次对人工智能公司自身的使用数据进行公开的独立研究。下面我们将讨论这些外部团队发现的内容、开展试点项目时我们的收获，以及我们在决定如何更广泛地扩展该计划时所考虑的因素。我们还将公开每个项目的汇总数据[。](https://huggingface.co/datasets/Anthropic/enabling-independent-research)

## 研究人员发现了什么

我们与三个研究小组建立了合作关系：斯坦福大学的[社会与语言技术实验室（SALT Lab）](https://cs.stanford.edu/~diyiy/group.html)、牛津大学的人类信息处理实验室[Human Information Processing Lab](https://humaninformationprocessing.com/)，以及评估前沿人工智能模型的非营利组织[METR](https://metr.org/)。每个小组都提出了自己的研究问题，并利用Anthropic Insights对2026年4月至5月期间约25万次Claude.ai或Claude Code对话进行了保护隐私的分析。

我们希望我们的外部合作伙伴能够拥有尽可能多的独立性，因此我们的合同审查权利仅限于用户隐私、可能帮助人们违反我们使用政策的信息、Anthropic 的机密信息以及研究准确性。否则，Anthropic对研究结果的内容没有发言权，研究人员也可以自由发表他们的结果，即使这对Anthropic来说不太方便。以下是一些早期结果。我们对这些方向感到兴奋，也期待其他人能在数据公开后发现更多内容。

**社交与语言技术实验室**研究了人类如何与AI合作。他们探讨了人们向AI提供哪些类型的工作、人类在完成这些工作中扮演什么角色，以及人类与AI合作在何处出现问题。他们发现：

- **人们将重要任务交给人工智能处理的程度高于预期。**先前的研究表明，人们通常将责任较低的任务委托给人工智能处理，而重要的任务（即影响他人或难以撤销的任务）则自己完成。但SALT实验室发现，超过一半的Claude对话中，人们都将重要任务交给人工智能处理。当人们寻求专业指导时，尤其是涉及法律或财务问题时，更有可能将重要工作交给Claude处理。
- **人们在与Claude合作时通常会指导并监督工作。**在近四分之三的对话中，人们设定方向，而Claude提供辅助，人们通常会调整其输出，而不是完全照搬。但即使是在指导Claude生成所需输出时，人们对Claude产生的内容的理解和学习程度也各不相同。
- **人们在与人工智能合作时通常会遇到一些摩擦。**然而，这种摩擦往往能带来积极效果。人们花费时间精力去观察 Claude 如何执行任务，识别请求中不明确或被误解的地方，并不断调整方向，这些努力最终会带来更好的结果——它们促使人们明确自己的意图，优化输出，或持续关注问题。

请[在此阅读他们的完整报告](https://www.alphaxiv.org/abs/2608.human-ai-collaboration-at-scalev1)。

**人类信息处理实验室**正在研究人们使用 Claude 时的感受以及这与 Claude 行为之间的关系。他们的初步结果表明：

- **人们使用人工智能时的感受与人工智能的行为密切相关。**研究人员发现，在对话中，人类和人工智能的行为模式会同时出现：Claude表现出友好态度时，人们也显得更积极。Claude拒绝或反对时，人们也会进行反驳。Claude表现得古怪时，人们则更加投入于思考。而Claude简单地提供帮助时，人们则显得满意。
- **人们使用人工智能时的体验与在网络其他部分上的体验非常相似。**研究人员发现，Claude对话中出现的专注、沮丧和愉悦等状态模式，与另一项关于日常网络浏览的研究结果非常相似，这表明人们与人工智能及其他数字活动的互动方式存在相似性。

他们仍在完成报告。一旦公开，我们将在此处添加链接。

METR正在评估编程代理在现实世界中的生产力提升情况，以及这些生产力增长如何在不同模型版本中发生变化。他们对Claude Code对话的分析仍在进行中，但初步结果表明：

- **更强大的模型可能为用户节省更多时间。** METR将Claude在没有AI的情况下完成任务所需时间的预测值与使用不同Claude模型的实际时间进行了对比。初步发现显示，新模型相比旧模型具有显著的速度提升。METR计划随着分析的深入分享更多结果。
- **AI能够较为准确地估算所需时间。**由于分析依赖于Claude对任务所需时间的判断，METR将这些判断与之前开发者研究中的已知完成时间进行了对比。Claude的估计结果与开发者实际花费的时间一致。
- **接下来：测量人工智能对研究的加速作用。**METR 正在继续研究他们的研究如何能够揭示人工智能在多大程度上加快了研究人员的工作，随着[人工智能开始更多地参与自身发展](https://www.anthropic.com/institute/recursive-self-improvement)，这一点可能变得越来越重要。

他们仍在完成报告。一旦公开，我们将在此处添加链接。

## 我们的团队学到了什么

在人工智能领域，共享使用数据几乎是前所未有的，因此这项试点项目既是一种实施此类程序的实验，也是以保护隐私的方式支持第三方研究的一种方式。保护用户隐私和研究人员独立性至关重要，而我们也成功实现了这两点。Anthropic Insights就是为这一目的而设计的——研究人员从未访问过原始对话，仅获取经过与内部工作相同的法律和隐私审查后的汇总结果。然而，所有这些使得该试点项目对于人工智能实验室常规研究速度来说较慢，且运行成本较高。这两个因素都给有效扩展该项目带来了挑战。关于我们如何进行这项试点的更多细节，请参见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)。下面我们将讨论我们的收获以及我们如何应对所面临的挑战。

**从不同的角度探讨同一个问题是非常有价值的。**我们一些合作伙伴的研究课题与内部正在开展的工作有重叠。例如，METR的提案与我们关于“[代理式编码与专业知识的持久回报](https://www.anthropic.com/research/claude-code-expertise)”的经济学研究类似。我们发现这种重叠很有价值：它让外部研究人员有机会研究类似的数据并得出自己的结论。这些结论是否与我们的研究结果一致，我们将在他们的研究进行中继续关注。我们还将METR与我们的经济学团队联系起来，发现这种合作改善了两个团队的工作质量。

**在内部有效的研究方法需要针对外部合作伙伴进行调整。**使用Anthropic Insights时，研究人员会提出这样的问题：“这个人想要什么样的指导？”然后Claude会在研究中的每一场对话中给出答案。这些答案随后会被分类；研究人员只能看到最终的分类结果以及属于每个类别的对话比例。由于我们依赖Claude的判断，该工具对问题的表述非常敏感；表述不准确的提问可能会将对话归入不准确的类别。由于没有人能够阅读原始对话，这些错误很难被发现。

内部方面，我们通过在数周时间内反复修改问题来管理这一过程。外部合作伙伴无法做到这一点，因为每次分享数据集之前都需要进行多次隐私审查，这将使研究变得不可行。因此，我们让他们在WildChat这个公开的人机对话数据集中测试他们的问题，他们可以自己对照原始对话来验证答案。但WildChat更倾向于非正式和创意性的使用，与Claude的流量不同，因此一些在WildChat上表现良好的问题，在应用于实际的Claude对话时可能会产生误导性的分类。我们通过提供关于如何解读Anthropic Insight输出的指导来解决这一问题（见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)）。未来，我们正在探索外部研究人员如何能够提前更有效地开发他们的问题和分类。

**保持透明度以揭露滥用行为，同时不纵容此类行为。**我们合作伙伴的Anthropic Insights输出中有些类别出现了违反我们的合理使用政策或服务条款的情况——例如，有一些类别涉及寻求禁止活动指导的人。我们认为公众应该了解对我们平台的滥用情况，因此我们分享了大部分此类违规案例。例外的是那些描述用户如何规避我们的保护措施而非他们尝试了什么行为的类别。在每项研究中，不到5%的类别和对话受到了影响，而在每种情况下，我们都告知研究人员我们修改或删除了哪些群组以及原因。作为常规操作，当Anthropic Insights发现此类违规行为时，我们会将汇总数据分享给我们的保护措施团队进行审核。这对我们未来与外部研究人员合作也非常重要。

## 展望未来

理解人工智能对社会的影响是一项艰巨的任务，仅靠人工智能公司难以完成。真正的监督需要外部研究人员对实际应用数据提出自己的问题，并独立发表他们的发现。

这个试点项目是一个实验：外部研究人员能否在不损害用户隐私的情况下对我们的平台进行独立研究？这项工作比我们预期的更具挑战性，我们也学到了许多教训，但到目前为止，答案似乎是肯定的。我们的合作伙伴进行了一些我们自己可能想不到的研究，每个人都向我们展示了关于人工智能实际影响的新信息。这是一项有前景的初步进展，但还有很长的路要走。

下一步是确定我们是否能够扩大该项目的规模，包括根据上述限制条件能够支持哪些类型的研究，以及同时能够运行多少项研究。我们开始进展缓慢，以确保隐私、安全和研究质量。我们希望了解研究人员的兴趣，并了解他们想研究什么内容。如果您是研究人员，并且访问 Anthropic Insights 能让你开展目前无法进行的工作，请填写[此表格](https://docs.google.com/forms/d/1PyyC-GU4Jra2WoXWcJjuFXZhM-lRxeBNnlh1tJv_2Jg/edit)。

## 附录

完整的附录可在[此处](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)查看。其中描述了我们如何运行该程序，包括我们如何选择了三个合作伙伴、编写了用于解释该程序目标的研究指南以及Anthropic Insights能做什么，还说明了每个项目从提案到研究设计再到分析的整个过程。此外，还包含了我们合作协议的细节，明确说明我们的合作伙伴可以在对Anthropic不利的情况下自由发布研究成果。我们还介绍了由伦敦帝国学院进行的第三方隐私审计结果，以及我们对所有发布数据的隐私威胁模型。同时提供了关于解读我们从合作伙伴Anthropic Insights研究中发布的数据的指导。
---

## 致谢

此外，我们感谢Miriam Chaum、Ishita Dasgupta、Esin Durmus、Adam Farina、Zoe Hitzig、Jerry Hong、Devin Kuokka、Hendson Lin、Maxim Massenkoff、Peter McCrory、Maryam Quasto、Nitarshan Rajkumar、Amie Rotherham、Divya Siddarth、Taylor Sorensen、Jerome Swannack、Alex Tamkin、Molly Villagra、Scott White和Charles Yang提供的有益建议、讨论、反馈和支持。

对于在这个项目中的合作，我们感谢斯坦福大学社会与语言技术实验室的Vishakh Padmakumar、Yijia Shao、Jennifer Wang、Diyi Yang和Dora Zhao，以及牛津大学人类信息处理实验室的Tsvetomira Dumbalska、Hannah Rose Kirk和Christopher Summerfield，还有METR的Joel Becker（现任职于Anthropic）、Daniel Paleka和Parker Whitfill。

对于进行第三方隐私审计，我们感谢Zexi Yao、Bozhidar Stevanoski、Peter Romov、Euodia Dodd、Xiaoxue Yang和Nataša Krčo。

## 引用

```
@online{handa2026enablingindependentresearch,
author = {Kunal Handa and Miranda Zhang and Gabriel Nicholas and Miles McCain and Ryan Heller and Saffron Huang and Thomas Millar and Suzanne Wang and Shan Carter and Mo Julapalli and Matt Kearney and Sarah Pollack and Judy Shen and Matthew Jagielski and Shaoyi Zhang and Heather Whitney and Ankur Rathi and Aisling Keenan and David Saunders and Jake Eaton and Sylvie Carr and Jack Clark and Michael Stern and Deep Ganguli},
title = {Enabling independent research on how people use Claude},
date = {2026-08-26},
year = {2026},
url = {www.anthropic.com/research/enabling-independent-research},
}

```
