---
title: "利用Claude加速药物研发的早期进展正在取得进展。"
lang: zh
source: "https://www.anthropic.com/research/early-progress-drug-development"
published: 2026-10-27
updated: 2026-11-13T22:37:05.582Z
categories: ["science"]
tags: ["Life sciences", "Partnerships", "Healthcare", "Discovery", "Beneficial Deployments"]
---

# 利用Claude加速药物研发的早期进展正在取得进展。

> 发布时间：2026-10-27 ｜ 分类：科学

**摘要：** 我们正着手一项重大计划，利用Claude加速药物研发进程。在过去的几个月里，我们的科学家与六个研发新药物的机构进行了深入的研究合作。

> 原文：[https://www.anthropic.com/research/early-progress-drug-development](https://www.anthropic.com/research/early-progress-drug-development)

*Anthropic 的**[生命科学团队](https://www.anthropic.com/science)**正在努力加速疾病治愈进程。在过去的几个月里，我们的科学家与六个研发新药物的机构建立了深入的研究合作关系：**[BigHat Biosciences](https://www.bighatbio.com/)**、**[Bristol Myers Squibb](https://www.bms.com/)**、**[Divergence Labs](https://divergencelabs.com/)**、**[Enveda](https://enveda.com/)**、**[Generate Biomedicines](https://generatebiomedicines.com/)**以及**[The Column Group](https://www.thecolumngroup.com/)**。我们也开始了自己的药物发现工作。通过这一过程，我们了解到Claude如何支持药物开发，以及我们需要如何进一步改进Claude以充分发挥人工智能在医学领域的潜力。我们计划在此基础上大幅扩大这项工作。*.

加速药物开发的机会有很多，甚至超越了最常讨论的人工智能应用，例如[提出新分子的初步设计](https://www.anthropic.com/research/Claude-accelerates- Protein-design)。开发药物涉及许多不同的任务：进行早期研究以确定药物的靶点和合适的药物类型，设计具有正确特性的分子，优化其以可靠地大规模生产，起草进行临床试验所需的监管文件，设计和管理这些试验等等。

我们实现人工智能在医疗领域应用价值的策略，在于让人工智能越来越多地参与所有这些任务。没有单一的问题需要解决；瓶颈分布在整个药物开发过程中。识别并解决这些瓶颈的最佳方式，就是深入参与真实的药物项目，涵盖多种不同的疾病领域和开发阶段。

因此，在过去的几个月里，我们与六家机构合作实现了这一目标。我们还开始了自己的药物发现工作，包括针对罕见儿童型肌肉营养不良症的项目，其中Claude负责大部分科学和运营工作。

这项工作通过三种方式实现我们的目标。首先，它使我们能够更好地理解模型在更广泛的药物研发任务中的优势和局限（根据目前的学习成果，我们已经优先进行了一些模型的改进）。其次，这些项目可以作为更广泛的生命科学领域的案例研究。如果Claude能够显著提高新疗法的应用率，我们就需要与更多的生物技术公司合作，并将Claude更深入地融入他们的研发流程中。第三，如果这些项目的进展持续顺利，它们自身也将产生直接影响。我们乐观地认为，其中一些项目可能会带来针对特定疾病的新有效药物，包括食物过敏、罕见儿童疾病以及多种癌症。

在这篇文章中，我们提供了与合作伙伴的最新进展，以及更详细地描述我们的思维过程、方法和早期结果的技术报告。然后我们简要概述我们下一步工作的方向。

## 案例研究

**Generate Biomedicines：模态工程。**Generate Biomedicines 一直致力于提高癌症治疗（称为 CAR T 细胞疗法）的实用性。这种疗法历来有助于治疗血细胞癌。 Generate 的目标是对其进行重新设计，使其也能治疗实体瘤癌症。为此，他们的目标是缩短治疗遗传指令的一部分，这将为适合其他类型癌症的额外指令创造空间。六生成科学家使用Claude Code提出了这部分的新设计。一种设计比标准版本短约 70%，在实验室测试中它更有效：它允许免疫细胞产生大约 10 倍数量的受体（它们用来发现癌细胞的蛋白质），它更有效地杀死肿瘤细胞，并且免疫细胞保持活跃的时间更长。 了解更多信息，并查看 [Generate 的技术报告](https://generatebiomedicines.com/publications/refactored-intracellular-domains-enhance-car-express-and-function/)。

**Divergence Labs：热门生成。**69美元了解更多信息，并参阅[Divergence的技术报告](https://divergencelabs.com/publications/ige-preprint.pdf)。

**BigHat Biosciences：先导化合物优化。**$6a了解更多信息，并参阅 [BigHat 的技术报告](https://www.bighatbio.com/bighat-anthropic-collaboration-report-10-27-2026)。

**Enveda：制造和文件提交。**进行临床试验时，公司需要记录显示每批新药都符合严格的质量标准，并需向监管机构提交申请等要求。在Enveda，制造化学家们高达75%的时间都用于处理文书工作。为了减轻负担，Enveda建立了一个系统，将所有制造文件与Claude连接，然后让Claude标记出可能的问题。在对1,061页文件进行测试后，Claude发现了人类审查者所发现的全部11个问题，并标记了他们遗漏的7个问题。通过这种方法，人工审查时间减少了89%，从超过25小时缩短到不到3小时。此外，Claude还撰写了两份重要监管文件的初稿。其中一份文件仅用了4小时完成，而手工完成则需要大约3个月。对于另一份文件，Enveda的标准人工审查过程只发现了一个小错误。 阅读更多内容，并查看[Enveda的技术报告](https://enveda.com/CMC-Document-Processor/)。

**专栏小组 (TCG)：公司创建。**$6b了解更多。

最近，我们还开始与 [Bristol Myers Squibb](https://www.bms.com/) (BMS) 合作，寻找并解决临床试验计划中的瓶颈。 BMS 正在使用 Claude 来评估临床试验中早期药物的计划，并估计这些试验成功的可能性。我们计划在 2027 年共同扩展这项工作，以了解其提高早期开发成功概率的潜力。

> *“我们在临床试验阶段使用 Claude 来分析专有数据，制定临床研究计划，并权衡研究成功的机会。Claude 根据单一提示生成了可靠的初步分析，帮助我们对不同的开发方案进行评估，否则需要几天时间才能完成。我们在完成所有这些工作的同时，确保了高度敏感数据的安全性。我们期待在整个管道中扩展这项工作，以支持投资组合级别的决策。”*

***Michael Pourdehnad，医学博士****，高级副总裁，血液学、肿瘤学和细胞治疗早期临床开发负责人。*

除了与这些合作伙伴合作外，我们也开始自行开展一些研究项目。我们收购了Mithril Medicine，这是一家单人公司，致力于开发两种罕见型肌营养不良症的治疗方法。其创始人Cody Tranbarger使用Claude来管理合同、物流以及与11个外部实验室的实验工作，并将Mithril运营的许多其他事务委托给Claude处理。因此，Mithril在不到18个月的时间里，将一种肌营养不良症的治疗方案从概念转化为在小鼠身上的有效结果。现在在Anthropic工作的Cody正在继续这项研究，并计划启动几个新的项目。如果他的药物候选产品能够取得成功，我们预计会在2028年底之前有一款药物准备好开始人体临床试验。阅读更多内容，请查看[我们的技术报告](https://assets.claude.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf)。

## 扩展我们在生命科学领域的工作

所有这些研究仍处于早期阶段。特别是，到目前为止，它大多处于临床前阶段，也就是说，在很大程度上，它还没有达到药物在人体上进行测试的阶段。随着这些药物项目的进展，以及我们与更多药物开发项目已处于临床阶段的组织合作，我们计划继续将Claude的角色扩展到临床试验中。

这项研究只是我们加速药物发现努力的一部分。最终，我们希望与尽可能多的药物开发研究人员分享我们的模型。为此，我们推出了[Claude Science](https://www.anthropic.com/news/claude-science-ai-workbench)，这是我们为研究人员提供的 AI 工作台，并且我们为[生命科学家提供了 Claude 学分](https://www.anthropic.com/news/ai-for-science-program)。我们还创建了[生命科学验证计划](https://www.anthropic.com/news/life-sciences-verification-program)，允许值得信赖的组织使用我们最强大的模型和更宽松的保障措施，这对于防止滥用是必要的，但可能会阻碍合法的生物学研究。 我们最近还发起了生命科学领域的[公开招募客座研究员](https://www.anthropic.com/news/open-call-guest-investigators-life-sciences)；我们正在寻求希望利用Claude来研究药物发现和其他领域的关键问题的研究小组的建议。

随着我们扩大生命科学研究，我们期待与更多组织合作。如果您在专注于药物发现的组织工作并且有兴趣与我们合作，您可以在下面联系我们。

**与我们联系**

如果您在专注于药物开发的组织工作并希望取得联系，请填写以下表格。
