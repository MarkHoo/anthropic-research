---
title: "迈向单义性：通过字典学习分解语言模型"
lang: zh
source: "https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning"
published: 2023-10-05
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Alignment"]
---

# 迈向单义性：通过字典学习分解语言模型

> 发布时间：2023-10-05 ｜ 分类：可解释性

**摘要：** 在最新的论文中，我们提出了比单个神经元更好的分析单位，并且我们构建了机制，使得我们可以在小型Transformer模型中找到这些单位。

> 原文：[https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)

### 摘要

在我们最新的论文《走向单义性：利用字典学习分解语言模型》中，我们提出了证据表明，比单个神经元更好的分析单位存在，并且我们建立了一种机制，可以在小型Transformer模型中找到这些单位。这些被称为特征的单元，对应于神经元激活的模式（线性组合）。这为我们将复杂的神经网络分解为我们可以理解的部分提供了途径，同时也继承了之前在神经科学、机器学习和统计学中解释高维系统的研究成果。在Transformer语言模型中，我们将一个包含512个神经元的层分解为超过4000个特征，这些特征分别代表DNA序列、法律语言、HTTP请求、希伯来语文本、营养说明等等多种内容。 当单独观察单个神经元的激活时，这些模型特性大多是看不见的。
