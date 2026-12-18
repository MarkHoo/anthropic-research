---
title: "将语言模型分解为易于理解的组成部分"
lang: zh
source: "https://www.anthropic.com/research/decomposing-language-models-into-understandable-components"
published: 2023-10-05
updated: 2026-10-09T16:58:02Z
categories: ["interpretability"]
tags: ["Interpretability", "Alignment", "Measurement and mitigation"]
---

# 将语言模型分解为易于理解的组成部分

> 发布时间：2023-10-05 ｜ 分类：可解释性

**摘要：** 我们概述了证据，表明存在比单个神经元更好的分析单元，并且我们已经构建了机器，可以让我们在小型变压器模型中找到这些单元。

> 原文：[https://www.anthropic.com/research/decomposing-language-models-into-understandable-components](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)

神经网络是基于数据训练的，而不是通过编程来遵循规则。随着训练的每一步，数百万甚至数十亿个参数都会被更新，以使模型在任务中表现得更好，最终，模型能够执行一系列令人眼花缭乱的行为。我们确实理解训练网络的数学运算——神经网络中的每个神经元都执行简单的算术——但我们不理解为什么这些数学运算会导致我们看到的行为。这使得诊断故障模式变得困难，难以知道如何修复它们，也难以证明模型是真正安全的。

神经科学家在理解人类行为的生物学基础方面也面临类似的问题。人脑中活跃的神经元必须以某种方式实现人的想法、感受和决策过程。数十年的神经科学研究已经揭示了大脑运作的许多机制，并使得针对癫痫等疾病的治疗成为可能，但仍有许多未知之处。幸运的是，对于试图理解人工神经网络的人来说，实验进行起来要容易得多。我们可以同时记录网络中每个神经元的激活情况，通过抑制或刺激它们来进行干预，并测试网络对任何可能输入的响应。不幸的是，事实证明单个神经元与网络行为之间并没有稳定的关联关系。 例如，在小型语言模型中，一个[单个神经元](https://transformer-circuits.pub/2023/monosemantic-features/vis/a-neurons.html#feature-83)在许多不相关的场景中都会活跃起来，包括：学术引用、英语对话、HTTP请求以及韩语文本。在经典的视觉模型中，一个[单个神经元](https://distill.pub/2017/feature-visualization/#diversity)会对猫的面部和汽车的前部做出反应。在一个不同的场景中，一个神经元的激活可能意味着不同的含义。

![](../../media/0298ebcf2061.webp)

在我们最新的论文[*迈向单义性：通过字典学习分解语言模型*](https://transformer- Circuits.pub/2023/monosemantic-features/index.html)中，我们概述了证据，表明存在比单个神经元更好的分析单元，并且我们已经构建了可以在小型变压器模型中找到这些单元的机制。这些单位称为特征，对应于神经元激活的模式（线性组合）。这提供了一条将复杂的神经网络分解为我们可以理解的部分的途径，并建立在之前解释神经科学、机器学习和统计学中高维系统的努力的基础上。

在 Transformer 语言模型中，我们将包含 512 个神经元的层分解为 4000 多个特征，这些特征分别表示 DNA 序列、法律语言、HTTP 请求、希伯来语文本、营养声明等等。当单独观察单个神经元的激活时，大多数模型属性是不可见的。

![](../../media/ee1e3defdac7.webp)

为了验证我们发现的特征比模型神经元更容易解释，我们让一位盲人评估者对其可解释性进行评分。特征（红色）的分数比神经元（青色）高得多。

![](../../media/9a535c885e3c.webp)

我们还采用“自动解释性”方法，使用大型语言模型生成小模型特征的简短描述，我们根据另一个模型根据该描述预测特征激活的能力对其进行评分。同样，特征的得分高于神经元，这提供了额外的证据，表明特征的激活及其对模型行为的下游影响具有一致的解释。

功能还提供了有针对性的模型引导方式。如下所示，人为激活某个功能会导致模型行为以可预测的方式发生变化。

![](../../media/13d29f880b9b.webp)

最后，我们缩小并查看整个功能集。我们发现，所学到的特征在不同模型之间很大程度上是通用的，因此通过研究一种模型中的特征所学到的经验教训可以推广到其他模型。我们还尝试调整我们学习的特征数量。我们发现这为[改变模型的分辨率](https://transformer- Circuits.pub/2023/monosemantic-features/index.html#phenomenology-feature-splitting)提供了一个“旋钮”：将模型分解为一小组特征提供了更容易理解的粗略视图，而将模型分解为一大组特征提供了更精细的视图，揭示了微妙的模型属性。

这项成果源于Anthropic对机制可解释性研究的投入——这是我们在AI安全领域长期致力于的研究方向之一。迄今为止，单个神经元不可解释的特性成为理解语言模型的机制层面的重大障碍。将神经元群体分解为可解释的特征有望克服这一障碍。我们希望这最终能让我们从内部监控和引导模型行为，从而提升安全性和可靠性，这对于企业和社会的应用至关重要。我们的下一个挑战是将这种方法从我们成功展示的小模型扩展到规模大得多且复杂得多的前沿模型。我们觉得，解读大型语言模型的下一个主要障碍是工程问题而非科学问题。 要了解更多关于此内容的信息，请阅读我们的论文*[Towards Monosemanticity: Decomposing Language Models With Dictionary Learning](https://transformer-circuits.pub/2023/monosemantic-features/index.html)*。
