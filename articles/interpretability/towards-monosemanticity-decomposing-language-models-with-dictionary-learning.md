---
title: "迈向单义性：用字典学习分解语言模型"
lang: zh
source: "https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning"
published: 2023-10-05
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Alignment"]
---

# 迈向单义性：用字典学习分解语言模型

> 发布时间：2023-10-05 ｜ 分类：可解释性

**摘要：** 在我们最新的论文中，我们概述了证据，表明存在比单个神经元更好的分析单元，而且我们已经构建了一套机制，使我们能在小型 Transformer 模型中找到这些单元。

> 原文：[https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)

### 摘要

在我们最新的论文《[<i>迈向单义性：用字典学习分解语言模型</i>](https://transformer-circuits.pub/2023/monosemantic-features)》中，我们概述了证据，表明存在比单个神经元更好的分析单元，而且我们已经构建了一套机制，使我们能在小型 Transformer 模型中找到这些单元。这些单元被称为特征，对应于神经元激活的模式（线性组合）。这为把复杂神经网络分解为我们可以理解的部分提供了一条路径，并建立在此前解释神经科学、机器学习和统计学中高维系统的努力之上。在一个 Transformer 语言模型中，我们把一个有 512 个神经元的层分解为 4000 多个特征，它们分别表征 DNA 序列、法律语言、HTTP 请求、希伯来语文本、营养声明等等。当孤立地查看单个神经元的激活时，大多数这些模型属性是不可见的。
