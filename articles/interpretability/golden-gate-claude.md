---
title: "Golden Gate Claude"
lang: zh
source: "https://www.anthropic.com/research/golden-gate-claude"
published: 2024-05-23
updated: 2026-10-09T02:50:35Z
categories: ["interpretability"]
tags: ["Interpretability", "Claude Sonnet", "Claude apps", "Alignment"]
---

# Golden Gate Claude

> 发布时间：2024-05-23 ｜ 分类：可解释性

> 原文：[https://www.anthropic.com/research/golden-gate-claude](https://www.anthropic.com/research/golden-gate-claude)

*更新：Golden Gate Claude曾作为研究演示在线运行了24小时，现在已不可用。如果您想了解我们关于Claude的可解释性及特征激活的研究情况，请查看*[*此文章*](https://www.anthropic.com/news/mapping-mind-language-model)*或我们的*[*完整研究论文*](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)*。*

周二，我们发布了一篇关于解读大型语言模型的重要新研究论文，其中我们开始详细解析我们的AI模型Claude 3 Sonnet的内部运作机制。在Claude的“大脑”中，我们发现了数百万个概念，当模型阅读相关文本或看到相关图像时这些概念会被激活，我们将其称为“特征”。

其中之一就是金门大桥的概念。我们发现，在Claude的神经网络中，有一种特定的神经元组合会在遇到这一最著名的旧金山地标的相关提及（或图片）时被激活。

我们不仅能够识别这些特征，还可以调整它们激活的强度，并观察 Claude 行为中的相应变化。

正如我们在研究论文中所述，当我们增强“金门大桥”特征的强度时，Claude的回应开始集中于金门大桥。其对大多数问题的回答也开始提到金门大桥，即使这些内容与问题没有直接关联。

如果你问这个“金门Claude”如何花费10美元，它会建议用这笔钱开车穿过金门桥并支付通行费。如果你让它写一个爱情故事，它就会讲述一个在雾天迫不及待要穿越心爱桥梁的汽车的故事。如果你问它想象中的样子是什么，它可能会告诉你它想象中的样子就是金门桥。

短期内，我们将让这个模型供所有人互动使用。你可以在[claude.ai](https://claude.ai)上与“金门Claude”交谈（只需点击右侧的金门标志）。请注意，这仅属于研究演示，而且这个特定模型可能会以一些意外甚至令人不悦的方式表现。

我们的目标就是让人们看到我们的可解释性工作能够产生的影响。我们能够发现并修改 Claude 中的这些特征，使我们更加确信我们开始理解大型语言模型真正的运作机制。这并非要求模型口头进行某种表演，也不是添加一个新的“系统提示”来给每个输入附加额外的文本，命令 Claude 假装自己是桥梁。也不是传统的“微调”方法，即使用额外的训练数据来创建一个新的黑箱，从而改变旧黑箱的行为。这是对模型内部激活机制中最基本的一些方面进行的精确、有针对性的调整。

正如我们在论文中所述，我们可以利用这些相同技术来调整*与安全性相关*特征的强度——比如与危险计算机代码、犯罪活动或欺骗行为相关的特征。我们相信，通过进一步研究，这项工作有助于使人工智能模型更加安全。
