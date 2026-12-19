---
title: "开源电路追踪工具"
lang: zh
source: "https://www.anthropic.com/research/open-source-circuit-tracing"
published: 2025-05-29
updated: 2026-10-13T17:55:00Z
categories: ["interpretability"]
tags: ["Interpretability", "Open source", "Research programs", "Partnerships"]
---

# 开源电路追踪工具

> 发布时间：2025-05-29 ｜ 分类：可解释性

**摘要：** 我们最近引入了一种新方法来追踪大型语言模型的思维。今天，我们将该方法开源，以便任何人都能在我们的研究基础上继续构建。

> 原文：[https://www.anthropic.com/research/open-source-circuit-tracing](https://www.anthropic.com/research/open-source-circuit-tracing)

在我们最近的可解释性研究中，我们引入了一种新方法来[追踪大型语言模型的思维](https://www.anthropic.com/research/tracing-thoughts-language-model)。今天，我们将该方法开源，以便任何人都能在我们的研究基础上继续构建。

我们的方法是生成<i>归因图</i>，它（部分地）揭示模型在决定某个特定输出时在内部采取的步骤。我们发布的开源[库](https://github.com/safety-research/circuit-tracer)支持在流行的开放权重模型上生成归因图——一个由 Neuronpedia 托管的前端让你能以交互方式探索这些图。

这个项目由我们[Anthropic Fellows](https://alignment.anthropic.com/2024/anthropic-fellows-program/)项目的参与者主导，并与[Decode Research](https://www.decoderesearch.org/)合作。

![Neuronpedia 上交互式图探索器 UI 的概览。](../../media/7c91f45978c8.webp)

<em>Neuronpedia 上交互式图探索器 UI 的概览。</em>

要开始使用，你可以访问 [Neuronpedia 界面](https://www.neuronpedia.org/gemma-2-2b/graph)，为你选择的提示生成并查看自己的归因图。对于更高级的用法和研究，你可以查看[代码仓库](https://github.com/safety-research/circuit-tracer)。这次发布使研究者能够：

1. <b>追踪电路</b>：在受支持的模型上生成自己的归因图；
1. <b>可视化、标注和分享</b>：在交互式前端中操作图；
1. <b>检验假说</b>：修改特征值并观察模型输出如何变化。

我们已经用这些工具研究了一些有趣的行为，比如 Gemma-2-2b 和 Llama-3.2-1b 中的多步推理和多语言表征——示例和分析见我们的演示[笔记本](https://github.com/safety-research/circuit-tracer/blob/main/demos/circuit_tracing_tutorial.ipynb)。我们也邀请社区帮助我们发现更多有趣的电路——作为启发，我们在演示笔记本和 Neuronpedia 上提供了一些尚未分析的额外归因图。

我们的 CEO Dario Amodei [最近写道](https://www.darioamodei.com/post/the-urgency-of-interpretability)关于可解释性研究的紧迫性：目前，我们对 AI 内部运作的理解远远落后于我们在 AI 能力上取得的进展。通过开源这些工具，我们希望让更广泛的社区更容易研究语言模型内部发生的事情。我们期待看到这些工具被应用于理解模型行为——以及对工具本身加以改进的扩展。

<i>这个开源电路发现库由</i><i>[Anthropic Fellows](https://alignment.anthropic.com/2024/anthropic-fellows-program/)</i><i> Michael Hanna 和 Mateusz Piotrowski 开发，由 Emmanuel Ameisen 和 Jack Lindsey 指导。Neuronpedia 集成由</i><i>[Decode Research](https://www.decoderesearch.org/)</i><i>实现（Neuronpedia 负责人：Johnny Lin；科学负责人／总监：Curt Tigges）。我们的 Gemma 图基于作为</i><i>[GemmaScope](https://ai.google.dev/gemma/docs/gemma_scope)</i><i>项目一部分训练的转码器。如有问题或反馈，请在 GitHub 上提出 issue。</i>
