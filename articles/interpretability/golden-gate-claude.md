---
title: "金门 Claude"
lang: zh
source: "https://www.anthropic.com/research/golden-gate-claude"
published: 2024-05-23
updated: 2026-10-09T02:50:35Z
categories: ["interpretability"]
tags: ["Interpretability", "Claude Sonnet", "Claude apps", "Alignment"]
---

# 金门 Claude

> 发布时间：2024-05-23 ｜ 分类：可解释性

> 原文：[https://www.anthropic.com/research/golden-gate-claude](https://www.anthropic.com/research/golden-gate-claude)

<i>更新：金门 Claude 作为研究演示在线开放了 24 小时，现已不再可用。如果你想了解更多关于我们可解释性研究以及 Claude 内部特征激活的信息，请参阅</i>[<i>这篇文章</i>](https://www.anthropic.com/news/mapping-mind-language-model)<i>或我们的</i>[<i>完整研究论文</i>](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)<i>。</i>

周二，我们[发布了一篇重要的新研究论文](https://www.anthropic.com/research/mapping-mind-language-model)，关于解读大型语言模型，在论文中我们开始绘制 AI 模型 Claude 3 Sonnet 的内部运作。在 Claude 的“心智”中，我们发现了数百万个概念，当模型读到相关文本或看到相关图像时，这些概念会被激活，我们称之为“特征”。

其中一个概念是金门大桥。我们发现，Claude 的神经网络中有一组特定的神经元组合，当它遇到提及（或图片）这座最著名的旧金山地标时就会被激活。

我们不仅能识别这些特征，还能调高或调低它们的激活强度，并观察到 Claude 行为上的相应变化。

正如我们在[研究论文中所解释的](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html#:~:text=For%20instance%2C%20we%20see%20that%20clamping%20the%20Golden%20Gate%20Bridge%20feature%2034M/31164353%20to%2010%C3%97%20its%20maximum%20activation%20value%20induces%20thematically%2Drelated%20model%20behavior)，当我们调高“金门大桥”特征的强度时，Claude 的回答开始聚焦于金门大桥。它对大多数查询的回复都开始提到金门大桥，即便这与问题并不直接相关。

如果你问这个“金门 Claude”如何花 10 美元，它会建议开车穿过金门大桥并付过桥费。如果你让它写一个爱情故事，它会讲一辆汽车迫不及待要在雾天驶过它心爱的桥。如果你问它想象自己长什么样，它很可能会告诉你，它想象自己看起来像金门大桥。

在短时间内，我们让所有人都能与这个模型互动。你可以在 [claude.ai](https://claude.ai) 上与“金门 Claude”交谈（只需点击右侧的金门标志）。请记住，这仅是一个研究演示，这个特定模型的行为可能有些出人意料——甚至令人不适。

我们的目标是让人们看到我们的可解释性工作能产生怎样的影响。我们能够在 Claude 内部找到并改变这些特征，这让我们更有信心，我们正在开始理解大型语言模型的真正运作方式。这并不是口头要求模型做某种表演，也不是添加一条新的“系统提示”，给每个输入附加额外文本，告诉 Claude 假装自己是一座桥。也不是传统的“微调”——我们用额外训练数据创建一个新的黑箱，去调整旧黑箱的行为。这是对模型内部激活的一些最基本方面做的精确、外科手术式的改变。

[正如我们在论文中所描述的](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)，我们可以用同样的技术来改变<i>安全相关</i>特征的强度——比如与危险计算机代码、犯罪活动或欺骗相关的特征。随着进一步研究，我们相信这项工作有助于让 AI 模型更安全。
