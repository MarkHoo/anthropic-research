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

**摘要：** 我们最近引入了一种追踪大型语言模型思维的新方法。今天，我们正在开源该方法，以便任何人都可以基于我们的研究进行进一步开发。

> 原文：[https://www.anthropic.com/research/open-source-circuit-tracing](https://www.anthropic.com/research/open-source-circuit-tracing)

在我们最近的可解释性研究中，我们引入了一种[追踪](https://www.anthropic.com/research/tracing-thoughts-language-model)大型语言模型思维的新方法。今天，我们正在开源该方法，以便任何人都可以基于我们的研究进行进一步开发。

我们的方法是通过生成*归因图*，这些图能够部分揭示模型在决定特定输出时内部所经历的步骤。我们发布的开源[库](https://github.com/safety-research/circuit-tracer)支持在流行的开放权重模型上生成归因图，而Neuronpedia提供的前端界面则允许您交互式地探索这些图。

该项目由我们的[Anthropic Fellows](https://alignment.anthropic.com/2024/anthropic-fellows-program/)项目的参与者与[Decode Research](https://www.decoderesearch.org/)合作推进。

![Neuronpedia上的交互式图探索器UI概览。](../../media/7c91f45978c8.webp)

*Neuronpedia上的交互式图探索器UI概览。*

要开始使用，你可以访问[Neuronpedia界面](https://www.neuronpedia.org/gemma-2-2b/graph)，生成并查看你选择的提示的归属图。对于更复杂的应用和研究，你可以查看[代码仓库](https://github.com/safety-research/circuit-tracer)。此版本使研究人员能够：

1. 在支持模型中通过生成自己的归属图来**追踪电路**；
1. 在交互式前端中**可视化、标注和分享**图表；
1. 通过修改特征值并观察模型输出的变化来**测试****假设**。

我们已经利用这些工具研究了Gemma-2-2b和Llama-3.2-1b中的有趣行为，如多步推理和多语言表示——请查看我们的演示[笔记本](https://github.com/safety-research/circuit-tracer/blob/main/demos/circuit_tracing_tutorial.ipynb)以了解相关示例和分析结果。我们还邀请社区协助我们寻找更多有趣的电路——作为灵感，我们在演示笔记本和Neuronpedia中提供了尚未分析的额外归属图。

我们的首席执行官达里奥·阿莫迪 [最近写道](https://www.darioamodei.com/post/the-urgency-of-interpretability)，强调了可解释性的重要性：目前，我们对人工智能内部运作机制的理解远远落后于我们在人工智能能力方面的进步。通过开源这些工具，我们希望让更广泛的社区能够更容易地研究语言模型内部的运作原理。我们期待看到这些工具在理解模型行为方面的应用，以及能改进这些工具本身的扩展功能。

*这个开源电路查找库是由**[Anthropic研究员](https://alignment.anthropic.com/2024/anthropic-fellows-program/)** Michael Hanna和Mateusz Piotrowski在Emmanuel Ameisen和Jack Lindsey的指导下开发的。Neuronpedia的集成工作由**[Decode Research](https://www.decoderesearch.org/)**完成（Neuronpedia负责人：Johnny Lin；Science团队负责人/导演：Curt Tigges）。我们的Gemma图表基于作为**[GemmaScope项目](https://ai.google.dev/gemma/docs/gemma_scope)**一部分训练的转码器。如有疑问或反馈，请在GitHub上打开问题报告。*
