---
title: "用 Claude 加速药物研发：早期进展"
lang: zh
source: "https://www.anthropic.com/research/early-progress-drug-development"
published: 2026-10-27
updated: 2026-11-13T22:37:05.582Z
categories: ["science"]
tags: ["Life sciences", "Partnerships", "Healthcare", "Discovery", "Beneficial Deployments"]
---

# 用 Claude 加速药物研发：早期进展

> 发布时间：2026-10-27 ｜ 分类：科学

**摘要：** 我们正处在一项重大努力的起点：用 Claude 加快药物研发。过去几个月里，我们的科学家与六家研发新药的组织建立了深度研究合作。

> 原文：[https://www.anthropic.com/research/early-progress-drug-development](https://www.anthropic.com/research/early-progress-drug-development)

<i>Anthropic 的</i><i>[生命科学团队](https://www.anthropic.com/science)</i><i>正致力于加速攻克疾病。过去几个月里，我们的科学家与六家研发新药的组织建立了深度研究合作：</i><i>[BigHat Biosciences](https://www.bighatbio.com/)</i><i>、</i><i>[Bristol Myers Squibb](https://www.bms.com/)</i><i>、</i><i>[Divergence Labs](https://divergencelabs.com/)</i><i>、</i><i>[Enveda](https://enveda.com/)</i><i>、</i><i>[Generate Biomedicines](https://generatebiomedicines.com/)</i><i>，以及</i><i>[The Column Group](https://www.thecolumngroup.com/)</i><i>。我们也已启动自有的药物发现项目。在此过程中，我们对 Claude 能怎样支撑药物研发、以及还需如何进一步改进 Claude 才能兑现 AI 在医学上的潜力，学到了很多。我们计划从这里开始大幅扩展这项工作</i>。

加快药物研发的机会很多，甚至不限于人们最常讨论的那些 AI 应用，比如为新分子[提出初始设计](https://www.anthropic.com/research/Claude-accelerates-protein-design)。研发一款药物涉及形形色色的任务：做早期研究以确定药物靶点及适合作用于该靶点的药物类型；设计出性质合适的分子；优化分子使其能可靠地规模化生产；起草开展临床试验所需的监管申报文件；设计并实施这些试验；以及远不止这些的其他工作。

我们实现 AI 医疗效益的策略，是让 AI 逐步参与到上述所有任务中。这里没有某一个待解决的单一问题；瓶颈分布在药物研发流程的各个角落。识别并逐一打通这些瓶颈最好的办法，就是深度介入真实的药物项目，横跨多个不同疾病领域与研发阶段。

因此在过去几个月里，我们与六家组织合作开展了这项工作。我们也启动了自己的药物发现项目，其中包括针对罕见儿童型肌营养不良的项目——Claude 在其中承担了大量科学与运营工作。

这项工作从三方面服务于我们的目标。第一，它让我们更好地理解模型在更广泛的药物研发任务中的优势与局限（我们已基于迄今所学，为模型排定了若干具体改进事项的优先级）。第二，这些项目可以成为更广泛生命科学共同体的案例研究。若 Claude 要显著提高新疗法的产出速度，我们就必须与更多生物技术公司合作，并把 Claude 更深度地融入它们的研发流程。第三，如果这些项目继续保持良好势头，它们本身也应产生直接影响。我们乐观地认为，其中一些有望针对所瞄准的疾病催生有效的新药，包括食物过敏、罕见儿童疾病以及若干种癌症。

在本文中，我们汇报与合作方取得的进展，并附上技术报告，更详细地说明我们的思路、方法与早期结果。随后简要勾勒接下来的工作方向。

## 案例研究

<b>Generate Biomedicines：疗法形式工程。</b>Generate Biomedicines 一直在提升一种名为 CAR T 细胞疗法的癌症治疗手段的实用性。该疗法历来主要用于治疗血细胞癌症；Generate 希望对其进行重新工程化，使之也能治疗实体瘤癌症。为此，他们打算缩短该疗法遗传指令中的一段，从而腾出空间容纳适用于其他癌症类型的额外指令。六名 Generate 的科学家用 Claude Code 为这一段提出新设计。其中一份设计比标准版本短约 70%，且在实验室测试中效果更好：它让免疫细胞产生的受体（用于识别癌细胞的蛋白）约多出 10 倍，更高效地杀死肿瘤细胞，且免疫细胞保持活性的时间更长。了解更多，并参见 [Generate 的技术报告](https://generatebiomedicines.com/publications/refactored-intracellular-domains-enhance-car-expression-and-function/)。

<b>Divergence Labs：苗头化合物生成。</b>$69了解更多，并参见 [Divergence 的技术报告](https://divergencelabs.com/publications/ige-preprint.pdf)。

<b>BigHat Biosciences：先导化合物优化。</b>$6a了解更多，并参见 [BigHat 的技术报告](https://www.bighatbio.com/bighat-anthropic-collaboration-report-10-27-2026)。

<b>Enveda：生产与申报。</b>要开展临床试验，企业需要有记录证明新药的每一批次都按严格质量标准生产，并向监管机构提交申请，此外还有其他要求。在 Enveda，生产化学家最多把 75% 的时间花在文书工作上。为减轻负担，Enveda 搭建了一套系统，把全部生产文档接入 Claude，再让 Claude 标记任何可能的问题。在 1,061 页文档的测试中，Claude 找出了人工审阅者发现的全部 11 个问题——还额外标出了他们漏掉的 7 个。这一方法把人工审阅时间减少了 89%，从 25 小时以上降到不足 3 小时。另外，Claude 起草了两份重要监管文件的初稿：其中一份耗时 4 小时，而人工撰写约需 3 个月；对另一份，Enveda 的标准人工审阅流程只发现了一处小错误。了解更多，并参见 [Enveda 的技术报告](https://enveda.com/CMC-Document-Processor/)。

<b>The Column Group（TCG）：公司创设。</b>$6b了解更多。

更近一些，我们还开始与 [Bristol Myers Squibb](https://www.bms.com/)（BMS）合作，寻找并解决临床试验规划中的瓶颈。BMS 正用 Claude 评估一款处于临床试验早期阶段药物的方案，并估算这些试验成功的可能性。我们计划共同在 2027 年扩展这项工作，以理解它对提高早期研发成功率的潜力。

> <i>「我们在临床试验阶段使用 Claude 分析专有数据、制定临床研究方案，并权衡研究成功的几率。仅凭一条提示，Claude 就生成了扎实的初步分析，为我们评估不同开发选项提供了依据，而这项工作原本需要数天才能完成。这一切都是在确保高度敏感数据安全的前提下做到的。我们期待把这项工作扩展到整个研发管线，以支持组合层面的决策。」</i>

<i><b>Michael Pourdehnad，医学博士</b></i><i>，高级副总裁，早期临床开发负责人，血液学、肿瘤学与细胞治疗。</i>

除与合作方的这些工作外，我们已开始自行运行部分研究项目。我们收购了 Mithril Medicine——一家由一人运营、一直在开发两种罕见型肌营养不良疗法的公司。其创始人 Cody Tranbarger 用 Claude 统筹与 11 家外部实验室的合同、物流和实验，并把 Mithril 运营的许多其他方面也交给了 Claude。结果是，Mithril 在不到 18 个月里，把一种针对某型肌营养不良的可能疗法从想法推进到了小鼠身上有前景的结果。如今 Cody 在 Anthropic 继续这项研究，并计划启动若干新项目。如果他的候选药物持续经得起检验，我们预计最早在 2028 年底就能有一款药物准备好启动人体临床试验。了解更多并参见[我们的技术报告](https://assets.claude.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf)。

## 拓展我们在生命科学领域的工作

所有这些研究仍处在早期阶段。尤其要说明的是，迄今它们大多属于<i>临床前</i>——也就是说，大体上还没到药物在人体中接受测试的阶段。随着这些药物项目推进，以及我们与更多药物研发项目已进入临床阶段的组织建立合作，我们计划继续把 Claude 的角色延伸到临床试验之中。

这项研究只是我们加速药物发现努力的一部分。归根结底，我们希望把模型交到尽可能多的药物研发研究者手中。为此，我们推出了面向研究者的 AI 工作台 [Claude Science](https://www.anthropic.com/news/claude-science-ai-workbench)，并向[生命科学家提供 Claude 额度](https://www.anthropic.com/news/ai-for-science-program)。我们还设立了[生命科学验证计划](https://www.anthropic.com/news/life-sciences-verification-program)，让可信的组织能够使用我们最强大的模型，并配套更宽松版本的安全防护——这些防护对防滥用是必要的，但也可能妨碍正当的生物学研究。我们最近还发起了生命科学领域[客座研究员的公开征集](https://www.anthropic.com/news/open-call-guest-investigators-life-sciences)；我们欢迎有意用 Claude 探究药物发现及其他领域关键问题的研究团队提交提案。

随着生命科学研究的扩展，我们期待与更多组织合作。如果你就职于专注药物发现的组织并有意与我们合作，可通过下方联系我们。

<b>联系我们</b>

如果你就职于专注药物研发的组织并希望取得联系，请填写以下表单。
