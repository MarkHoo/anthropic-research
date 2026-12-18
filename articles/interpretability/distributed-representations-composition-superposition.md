---
title: "分布式表示：合成和叠加"
lang: zh
source: "https://www.anthropic.com/research/distributed-representations-composition-superposition"
published: 2023-05-04
updated: 2026-09-28T03:21:42Z
categories: ["interpretability"]
tags: ["Interpretability"]
---

# 分布式表示：合成和叠加

> 发布时间：2023-05-04 ｜ 分类：可解释性

**摘要：** 自从发表关于叠加的原始论文以来，我们有更多的时间来反思主题之间的关系并与人们讨论，并且希望扩展我们之前在相关工作部分中的讨论并分享一些想法。

> 原文：[https://www.anthropic.com/research/distributed-representations-composition-superposition](https://www.anthropic.com/research/distributed-representations-composition-superposition)

### 摘要

分布式表示是神经科学和人工智能联结主义方法中的经典思想。我们经常被问到我们的叠加工作与它有何关系。自从发表关于叠加的[关于叠加的原始论文](https://transformer- Circuits.pub/2022/toy_model/index.html)以来，我们有更多的时间思考主题之间的关系并与人们讨论，并且希望在相关工作部分中扩展我们的[早期讨论](https://transformer- Circuits.pub/2022/toy_model/index.html#lated-codes)并分享没什么想法。 （我们非常关心分布式表示的叠加和结构，因为将表示分解为独立的组件[对于摆脱维数灾难](https://transformer- Circuits.pub/2022/mech-interp-essay/index.html)和理解神经网络是必要的。）

在我们看来，“分布式表示”可能被理解为包含两种不同的想法，我们将其称为“组合”和“叠加”。 1 分布式表示的这两种不同概念在泛化以及可以从它们线性计算哪些函数方面具有非常不同的属性。虽然表示可以同时使用两者，但需要进行权衡，使它们从根本上处于紧张状态！ 2

为了使这一点具体化，我们将考虑神经元代表不同颜色形状的几种可能方式。 这些可爱的例子借自 [Thorpe (1989)](https://persee.fr/doc/intel_0769-4113_1989_num_8_2_873)，他创建它们是为了演示神经科学中“本地代码”和“分布式代码”概念之间的各种可能性。索普提供了四个示例代码——“本地”、“半本地”、“半分布式”和“高分布式”。传统上，这些可能被视为介于“本地”和“分布式”之间。我们将再次考虑这些例子，并提供另一种观点，其中例子在叠加和合成的两个不同维度上有所不同。继索普之后，本笔记将重点关注神经元具有二元激活的示例。这大大简化了可能性的空间，但它仍然是一个足够丰富的空间来提出有趣的问题
