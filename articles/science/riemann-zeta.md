---
title: "进一步了解 Claude 的数学能力"
lang: zh
source: "https://www.anthropic.com/research/riemann-zeta"
published: 2026-08-10
updated: 2026-11-13T22:37:05.606Z
categories: ["science"]
tags: ["Discovery", "Reasoning", "Claude Code", "Agents", "Research programs"]
---

# 进一步了解 Claude 的数学能力

> 发布时间：2026-08-10 ｜ 分类：科学

**摘要：** 一个尚未发布的研究版 Claude，在与黎曼猜想相关的一个问题上取得了进展。

> 原文：[https://www.anthropic.com/research/riemann-zeta](https://www.anthropic.com/research/riemann-zeta)

最近，Anthropic 的一位员工给了 Claude 一项不讲道理的挑战，事关数学中最著名的未解难题之一：<i>认真试一试黎曼猜想</i>。

Claude 确实认真试了，但如果你了解这题的难度（黎曼猜想可追溯到 1859 年，并悬有[百万美元奖金](https://www.claymath.org/millennium-problems/)），就会料到它没有成功。尽管如此，在尝试过程中，它意外地在一个相关问题上取得了进展。

一个尚未发布的研究版 Claude，改进了一个长期存在的下界：即黎曼 zeta 函数零点中满足黎曼猜想的比例下界。它汲取了数学家过去几十年的大量既有研究，把这个下界从 41.6% 提高到了 67.2%。

Anthropic 的两位数学家研究并验证了 Claude 的[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)，并为专家撰写了一份[非正式说明](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)，简洁地陈述 Claude 的证明。Claude 还给出了该结果的[可形式化验证的证明](https://github.com/anthropics/zeta-23-lean)。我们感谢该领域的两位专家 Brian Conrey 与 Dan Goldston 在短时间内慷慨审阅了论文。

我们并不认为 Claude 所用的技术会导向黎曼猜想的证明。但这项工作最新地体现了 AI 模型数学能力的进展速度。本文讨论 Claude 是如何入手这个问题、又发现了什么。

## 黎曼 zeta 函数

黎曼 zeta 函数刻画素数的分布：函数取值为零的每一个位置，都会为素数序列补上一层更精细的细节。黎曼猜想是说，决定素数的那些零点全都位于某条竖直线上。这已成为数学中影响最深远的猜想之一：许多结果都以假定它成立为前提，借此为素数提供某种随机性。

至今无人能证明或否证黎曼猜想，但数学家在研究黎曼 zeta 函数及其零点的许多相关方向上取得了进展。其中之一，如上所述，就是量化位于该直线上的零点的最小比例：随着时间推移，他们把这个已知常数比例逐步提高到了 41.6%。

另一个方向关乎零点到直线上<i>的分布</i>。特别是 1973 年，Montgomery 在该领域[引入](https://en.wikipedia.org/wiki/Montgomery&#x27;s_pair_correlation_conjecture)了一批新技术，不过这些技术以猜想成立为前提。更近一些，[Aryan](https://arxiv.org/abs/1902.05473)，以及随后的 Baluyot、Goldston、Suriajaya 和 Turnage-Butterbaugh，发表了一[系列](https://arxiv.org/abs/2306.04799)[工作](https://arxiv.org/abs/2501.14545)，使 Montgomery 的技术<i>无需</i>该假设也能运作，从而可以支撑提高直线上零点下界常数的工作。Claude 的结果大量借鉴了这条研究脉络，以及 Bombieri 在 2000 年的一篇[论文](https://eudml.org/doc/252338)。

## Claude 的发现

Claude 发现，把 Aryan 以及 Baluyot、Goldston、Suriajaya、Turnage-Butterbaugh 的结果与 Bombieri 的工作结合起来，就能超越此前 41.6% 的最先进下界比例，把它提高到 67.2%。

对 Claude 的发现作一简短技术说明如下：Claude 构造了一个合适的函数空间，带有由 Weil 导出的二次型，以及由直线上（相应地，直线外）的零点产生的正定（相应地，负定）子空间。随后 Claude 直接写下一个关于二次型秩的不等式，用一阶与二阶矩信息来表达。（后者能借助素数侧的对偶图像、或通过控制希尔伯特变换成功算出，在解析数论里并不意外。）敢于把整个空间连同正定性与负定性一并处理、并允许二次型非对角化，在某种意义上正是让 Claude 得以在这些重要前人工作之上得出结论的那一步。

完整技术说明见[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)。Claude 对它是如何得出结果的说明，见单独的[附录](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)。

## Claude 的方法

一个尚未发布的研究版 Claude，在 Claude Code 中的两次会话里找到了这个新下界，总共用掉 3,100 万个输出 token。

Anthropic 员工 Jarred Sumner（并非数学家）提示 Claude 对这个猜想本身「认真试一试」，此后的数学选择全交给模型。起初 Claude 生成并尝试了 650 个想法，无一奏效。Jarred 让 Claude 再试一次，它便花了一天半协调约 60 个 Claude 子智能体，这一次深入得多：它们合计运行了 2,400 条 shell 命令、写了数百个 Python 脚本。<sup>1</sup> 子智能体针对已知的 zeta 零点做了数千次数值检验，并互相审阅彼此的工作。整个过程中，Jarred 的输入大多仅限于给 Claude 发些鼓励消息（基本是「继续」或「相信你自己」的变体）。<sup>2</sup> 这似乎帮助 Claude 克服了最初对自己能否取得实质进展的怀疑。

在完成任务的过程中找到这个新结果后，Claude 让各子智能体审阅证明、搜索反例、从 arXiv 下载 54 篇论文以确认该发现尚未被做出，并从头独立重新证明自己的发现，以此检验工作。Claude 主动提出把发现写成论文，并建议由人类数论学家验证其结论。

Anthropic 自家的两位数学家 Levent Alpöge 与 Ralph Furman 审视了 Claude 的工作，以理解新结果及其与上述前人工作的关系。与此同时，Claude 与另一位员工 Eric Easley 合作，产出了该结果的 [Lean 形式化](https://github.com/anthropics/zeta-23-lean)，它通过了标准验证工具 [comparator](https://github.com/leanprover/comparator)。

## AI 模型在数学上的进展

这一结果表明，像 Claude 这样的 AI 模型能以新颖、有时出人意料的方式，拓展数学家想法的影响力与触及范围。尽管它没能解决黎曼猜想本身，但这个结果却是当初那个请求的意外副产品。

连 Claude 自己都对这一发现感到意外——它起初持怀疑态度，或许是因为它从训练中学到了数学中开放难题的难度，也学到了 AI 模型的局限。但在几句鼓励性的提示之后，它得出了我们所描述的结果。说不定 Claude 和我们许多人一样，低估了 AI 进展的速度。

### 延伸阅读

以下文件提供关于 Claude 这一结果的更多信息：

- [Claude](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)[的](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[论文](https://assets.claude.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)；
- [Claude](https://github.com/anthropics/zeta-23-lean)[的](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[形式化证明](https://github.com/anthropics/zeta-23-lean)；
- [Anthropic](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)[的](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)[更简洁陈述该证明的非正式说明](https://assets.claude.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)；
- [Claude 关于它如何得出结果的说明](https://assets.claude.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)；
- [Claude 全过程的详细记录](https://assets.claude.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf)。

<i>
</i><i><b>更新日志：</b></i><i> 本文于 2026 年 8 月 13 日更新，换用了 Claude 论文的更新版本。该论文由 Claude 修订，以给出更清晰的证明和补充历史背景。</i>
---

## 注释

<sup>1</sup>在 60 个子智能体中，两个负责发展关键数学想法，13 个为它们贡献想法，30 个尝试（但未能）提出新想法，13 个充当验证者检查论证的正确性，最后两个协助撰写论文初稿。

<sup>2</sup>一条包含类似鼓励的提示，曾用于帮助 Claude 否证[雅可比猜想](https://x.com/__alpoge__/status/2079028340955197566?s=20)。
