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

2025 年 10 月，我们推出了 [Petri](https://www.anthropic.com/research/petri-open-source-auditing)，这是一个开源对齐测试工具箱，可应用于任何大型语言模型。 Petri 是我们人类研究员计划的一部分而开发的，可用于快速、轻松地测试人工智能模型是否存在欺骗、阿谀奉承以及与有害请求合作等倾向。这是我们开发对整个人工智能开发社区开放且有用的对齐工具的努力的一部分。

自Claude Sonnet 4.5以来，Petri就一直参与我们对所有Claude模型的对齐评估工作。它比较了新模型在一系列与对齐相关的场景中的表现，这些场景由单独的“审计者”模型进行模拟。随后，另一个“评判者”模型会对这些结果文本中的错位行为进行评分。

我们很高兴看到外部组织使用Petri：例如，英国的AI安全研究所将其作为评估模型破坏人工智能研究倾向方式的重要部分[重要组成部分](https://arxiv.org/abs/2604.00788)。

我们现在正在将Petri更新到第三个版本。以下是一些主要变化：

- *适应性。*Petri 3.0包含重大的架构变更，使用户能够将其适应于更多用途，特别是通过将审计者模型和目标模型拆分为可单独调整的独立组件；
- *现实主义。*尽管对齐研究人员试图使测试看起来更真实，但模型通常可以从设置中的各种人为因素中推断出它实际上是测试的一部分。如果模型知道自己正在接受评估，研究人员就无法再了解模型的一般行为。 Petri 的一个附加组件（我们称之为“Dish”）使设置更加真实，例如，通过使用模型的真实系统提示符和真实模型部署中使用的真实“支架”（围绕模型以帮助其实现目标的软件）来运行测试；
- *深度*。我们现在已将 Petri 与我们的其他开源对齐工具 [Bloom](https://www.anthropic.com/research/bloom) 集成，它可以对特定选择的行为进行更深入的评估（与 Petri 的更广泛的方法相比）。

我们也在为Petri提供新的发展环境。我们已经将其开发工作交给了AI评估非营利组织[Meridian Labs](https://meridianlabs.ai/)。这一举措与我们将模型上下文协议（MCP）捐赠给Linux基金会类似，将帮助确保Petri不受任何AI实验室的影响，从而使其成果在整个行业及更广泛领域被视为中立且可信。

作为Meridian Labs的一部分，Petri与[Inspect](https://inspect.aisi.org.uk/)和[Scout](https://meridianlabs-ai.github.io/inspect_scout/)等其他工具共同构建了一个对实验室、独立研究人员和政府都开放的技术平台。在对AI模型行为的可靠测试变得至关重要之际，这一举措尤为重要。

您可以在[Meridian Labs博客](https://meridianlabs.ai/blog/posts/introducing-petri-3/)上阅读更多关于Petri 3.0的信息。

关于安装和使用的说明可在[Petri网站](https://meridianlabs-ai.github.io/inspect_petri/)找到。
