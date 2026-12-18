---
title: "进一步了解Claude的数学能力"
lang: zh
source: "https://www.anthropic.com/research/riemann-zeta"
published: 2026-08-10
updated: 2026-11-13T22:37:05.606Z
categories: ["science"]
tags: ["Discovery", "Reasoning", "Claude Code", "Agents", "Research programs"]
---

# 进一步了解Claude的数学能力

> 发布时间：2026-08-10 ｜ 分类：科学

**摘要：** 未发布的Claude研究版本在与黎曼假设相关的问题上取得了进展。

> 原文：[https://www.anthropic.com/research/riemann-zeta](https://www.anthropic.com/research/riemann-zeta)

最近，Anthropic 的一名员工给Claude提出了一个不合理的挑战。这个挑战与数学中最著名的未解问题之一有关：*尝试解决黎曼假设*。

Claude确实进行了尝试，但正如您所预期的那样，鉴于这项任务的难度（黎曼假设可追溯到1859年，并且有一个[百万美元的奖励](https://www.claymath.org/millennium-problems/)），它未能成功。不过，在尝试过程中，它意外地在相关问题上取得了进展。

尚未发布的Claude研究版本在关于黎曼ζ函数中满足黎曼假设的零值比例的长期下限方面取得了进展。基于数学家过去几十年中的大量研究，这一下限已从41.6%提升至67.2%。

Anthropic 的两位数学家研究了Claude的[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)，并对其进行了验证，并为专家们撰写了[非正式说明](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)，简明扼要地阐述Claude的证明过程。Claude还提供了其结果的[形式可验证证明](https://github.com/anthropics/zeta-23-lean)。我们感谢Brian Conrey和Dan Goldston这两位该领域的专家，他们在短时间内慷慨地审查了这篇论文。

我们并不期望Claude所使用的技术能够证明黎曼假设。但其工作展示了人工智能模型在数学能力方面进展的迅速。在本文中，我们将讨论Claude是如何解决这个问题的以及他的发现。

## 黎曼ζ函数

黎曼ζ函数描述了质数的分布：函数取值为零的每个位置都使得质数列表更加精确。黎曼假设认为决定质数的零点都存在于某条垂直线上。这已成为数学中最重要的猜想之一：许多结果都依赖于这一假设，以在质数中引入某种随机性。

目前还没有人能够证明或反驳黎曼假设，但数学家们在研究黎曼ζ函数及其零点方面在许多相关领域取得了进展。其中一项研究就是量化零点中最小比例位于某直线上的情况：随着时间的推移，这一已知的恒定比例逐渐上升到了41.6%。

另一个研究方向涉及线上零值的<a>分布</a>问题。特别是，在1973年，蒙哥马利提出了该领域的一些新技术，尽管这些技术假设该假设成立。最近，Aryan以及之后的Baluyot、Goldston、Suriajaya和Turnage-Butterbaugh发表了一系列<a>论文</a> [系列](https://arxiv.org/abs/2306.04799)，使得蒙哥马利的技术能够在没有该假设的情况下使用，这意味着它们可以支持提高线上零值下界常数的研究。Claude的结果在很大程度上基于这一研究方向，此外还有Bombieri在2000年发表的<a>论文</a>。

## Claude的发现

Claude发现，将亚里亚和巴卢约特、戈尔德斯顿、苏里亚贾亚以及特纳吉-巴特鲍的结果与邦比耶里的研究结合起来，可以超越之前的极限下限比例41.6%，将其提高到67.2%。

Claude的发现有一个简短的技术性解释如下：Claude构造了一个合适的函数空间，该空间由Weil引入的二次形式构成，并且包含由直线上的零点产生的正定（分别是负定）子空间。然后Claude简单地根据第一和第二矩信息写出一个关于二次形式秩的不等式。（在解析数论中，通过素数对偶图像或通过控制Hilbert变换来成功计算后者并不令人惊讶。）能够同时考虑正定和负定的性质，并允许二次形式不是对角线的，这种勇气在某种程度上使得Claude能够基于重要的先前工作得出结论。

完整的技术说明可在[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)中找到。Claude如何得出其结果的解释则可以在单独的附录[这里](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)查看。

## Claude的方法论

未发布的研究版本Claude在Claude Code中通过两次会话使用了总计3100万个输出标记来找到新的下界。

Jarred Sumner作为Anthropic 的员工（且不是数学家），鼓励Claude真正尝试验证这个假设，而数学方面的选择则由模型自行决定。最初，Claude生成并尝试了650种想法，但都没有成功。Jarred又鼓励Claude再次尝试，结果它花了一天半的时间协调大约60个Claude子代理，这次进展更为深入：它们共同执行了2,400条壳命令，并编写了数百个Python脚本。<sup>1</sup>这些子代理对已知的zeta零点进行了数千次数值检验，并互相审查彼此的工作。在整个过程中，Jarred的主要作用就是发送鼓励信息给Claude（主要是“继续前进”或“相信自己”之类的话语）。<sup>2</sup>这似乎帮助Claude克服了最初的一些怀疑，相信它能够取得有意义的进展。

在尝试完成任务时发现了这一新结果，Claude通过让不同的子代理审查证明、寻找反例、从arXiv下载54篇论文以确认该发现尚未被他人提出，并独立从头重新验证该发现来测试其工作。Claude主动提出将其发现写成一篇论文，并建议一位人类数论专家对其发现进行验证。

Anthropic 的两位数学家Levent Alpöge和Ralph Furman研究了Claude的工作，以了解这些新结果及其与上述先前工作的关系。与此同时，Claude与另一名员工Eric Easley合作，对该结果进行了[Lean形式化表达](https://github.com/anthropics/zeta-23-lean)，该表达通过了标准验证工具[comparator](https://github.com/leanprover/comparator)的检验。

## 人工智能模型在数学领域的进展

这一结果表明，像Claude这样的AI模型能够以新颖且有时令人惊讶的方式扩展数学家的思想的影响力和范围。尽管它无法解决黎曼假设问题本身，但这一成果却是最初请求的不预期副产品。

就连Claude对自己发现的结果也感到惊讶——起初它持怀疑态度，可能是因为从训练中了解到数学中开放问题的难度以及AI模型的局限性。但在一些鼓励性的提示下，它得出了我们所描述的这一结果。也许Claude和我们许多人一样，低估了AI发展的速度。

### 进一步阅读

以下是提供有关Claude结果更多信息的文件列表：

- [Claude](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)[’](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf);
- [Claude](https://github.com/anthropics/zeta-23-lean)[’](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[的正式化](https://github.com/anthropics/zeta-23-lean);
- [Anthropic](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)[’](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[一份非正式说明，更简洁地阐述了证明过程](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf);
- [Claude对其如何得出结果的解释](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf);
- [Claude处理过程的详细记录](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf).

*
****更新日志：****此帖子于2026年8月13日更新，包含Claude论文的修订版本。该论文由Claude重新修改，以提供更清晰的证明和更多历史背景信息。*
---

## 注释

<sup>1</sup>在60名子代理人中，有两人负责开发关键数学思想，13人向这些代理人提供想法，30人尝试（但未能）开发新想法，13人担任验证者以检查论证的正确性，最后两名则协助撰写了初始论文。

使用了包含类似鼓励语的<sup>2</sup>A提示来帮助Claude反驳[雅可比矩阵猜想](https://x.com/__alpoge__/status/2079028340955197566?s=20)。
