---
title: "分布式表征：组合与叠加"
lang: zh
source: "https://www.anthropic.com/research/distributed-representations-composition-superposition"
published: 2023-05-04
updated: 2026-09-28T03:21:42Z
categories: ["interpretability"]
tags: ["Interpretability"]
---

# 分布式表征：组合与叠加

> 发布时间：2023-05-04 ｜ 分类：可解释性

**摘要：** 自我们发表关于叠加的原始论文以来，我们有了更多时间来反思这些主题之间的关系，并与他人讨论，因此想扩展我们在相关工作部分中早先的讨论，并分享一些想法。

> 原文：[https://www.anthropic.com/research/distributed-representations-composition-superposition](https://www.anthropic.com/research/distributed-representations-composition-superposition)

### 摘要

分布式表征是神经科学和 AI 的连接主义方法中都有的经典思想。我们经常被问到我们的叠加工作与它有何关系。自我们发表关于叠加的[原始论文](https://transformer-circuits.pub/2022/toy_model/index.html)以来，我们有了更多时间来反思这些主题之间的关系，并与他人讨论，因此想扩展我们在相关工作部分中[早先的讨论](https://transformer-circuits.pub/2022/toy_model/index.html#related-codes)并分享一些想法。（我们非常在意叠加和分布式表征的结构，因为把表征分解为独立的组成部分[是摆脱维度诅咒所必需的](https://transformer-circuits.pub/2022/mech-interp-essay/index.html)，也是理解神经网络所必需的。）

在我们看来，“分布式表征”似乎可以理解为包含两种不同的思想，我们称之为“组合”和“叠加”。这两种不同的分布式表征概念在泛化以及可以从它们线性计算哪些函数方面，具有非常不同的性质。虽然一个表征可以同时使用两者，但存在一种权衡，使它们从根本上处于张力之中！2

为使这一点具体化，我们将考虑神经元可能表示不同颜色形状的几种潜在方式。这些可爱的例子取自 [Thorpe（1989）](https://persee.fr/doc/intel_0769-4113_1989_num_8_2_873)，他创建这些例子是为了展示神经科学中“局部编码”和“分布式编码”思想之间的各种可能性。Thorpe 提供了四个示例编码——“局部的”“半局部的”“半分布式的”和“高度分布式的”。传统上，这些可能被视为处于“局部”与“分布式”之间的一个谱系上。我们将再次考虑这些例子，并提供一种替代观点，即这些例子而是在叠加和组合这两个不同维度上变化。

沿用 Thorpe 的思路，本短评将聚焦神经元具有二元激活的例子。这极大简化了可能性的空间，但它仍然足够丰富，足以包含有趣的问题。
