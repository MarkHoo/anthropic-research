---
title: "捐赠我们的开源对齐工具"
lang: zh
source: "https://www.anthropic.com/research/donating-open-source-petri"
published: 2026-05-07
updated: 2026-10-13T17:54:11Z
categories: ["alignment"]
tags: ["Open source", "Alignment", "Safety evaluations", "Nonprofits"]
---

# 捐赠我们的开源对齐工具

> 发布时间：2026-05-07 ｜ 分类：对齐

> 原文：[https://www.anthropic.com/research/donating-open-source-petri](https://www.anthropic.com/research/donating-open-source-petri)

2025 年 10 月，我们推出了 [Petri](https://www.anthropic.com/research/petri-open-source-auditing)：一套可应用于任何大语言模型的开源对齐测试工具箱。Petri 是在我们的 Anthropic 研究员计划（Anthropic Fellows）中开发的，可用于快速、便捷地检测 AI 模型是否存在欺骗、谄媚、配合有害请求等令人担忧的倾向。这是我们开发开放、且对整个 AI 开发社区有用的对齐工具的一项努力。

自 Claude Sonnet 4.5 起，Petri 已成为我们对每个 Claude 模型进行对齐评估的一部分。它由一个独立的“审计员”模型模拟一系列与对齐相关的场景，并比较新模型在这些场景中的行为。随后再由另一个“裁判”模型对生成的对话记录打分，评估其中的失配行为。

我们很高兴看到 Petri 被外部机构使用：例如，英国 AI 安全研究所（AISI）将其作为评估模型破坏 AI 研究倾向的[重要组成部分](https://arxiv.org/abs/2604.00788)。

我们目前正在将 Petri 更新到第三个版本。以下是其中一些最重要的变化：

- <i>适应性。</i>Petri 3.0 进行了重大的架构调整，使用户能将其适配到更多用途，尤其是将审计员模型与目标模型拆分为两个可分别调整的独立组件；
- <i>真实性。</i>尽管对齐研究人员努力让测试显得真实，模型往往仍能根据测试设置中的各种人为痕迹推断出自己正处于测试之中。而一旦模型意识到自己正被评估，研究人员就无法再观察到模型<i>一般情况下</i>的行为。我们为 Petri 增加了一个名为“Dish”的附加组件，使测试设置逼真得多，例如使用模型真实系统提示词，以及真实模型部署中才会使用的真实“脚手架”（scaffold，即包裹在模型外部、帮助其达成目标的软件）来运行测试；
- <i>深度</i>。我们现已将 Petri 与我们的另一款开源对齐工具 [Bloom](https://www.anthropic.com/research/bloom) 集成；相比 Petri 覆盖面更广的方式，Bloom 能够对选定的特定行为进行深入得多的评估。

我们还将为 Petri 寻找一个新的归宿。我们已将其开发工作移交给了 [Meridian Labs](https://meridianlabs.ai/)——一家非营利 AI 评估机构。此举类似于我们此前将模型上下文协议（MCP）[捐赠](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)给 Linux 基金会，将有助于确保 Petri 保持独立于任何 AI 实验室，从而使其结果被业内及更广泛的相关方视为中立、可信。

作为 Meridian Labs 的一员，Petri 与 [Inspect](https://inspect.aisi.org.uk/)、[Scout](https://meridianlabs-ai.github.io/inspect_scout/) 等工具并肩，共同构建起一个对实验室、独立研究者和政府均开放的技术栈——在可靠测试 AI 模型行为比以往任何时候都更加重要的当下。

你可以在 [Meridian Labs 博客](https://meridianlabs.ai/blog/posts/introducing-petri-3/)上阅读更多关于 Petri 3.0 的内容。

Petri 的安装与使用说明可在 [Petri 官网](https://meridianlabs-ai.github.io/inspect_petri/)上找到。
