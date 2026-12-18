---
title: "配备网络工具包的LLMs可以在企业级计算机网络上执行多阶段网络操作。"
lang: zh
source: "https://www.anthropic.com/research/cyber-toolkits"
published: 2025-06-13
updated: 2026-10-23T20:56:37Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Tool use", "Safety evaluations", "Agents", "Partnerships"]
---

# 配备网络工具包的LLMs可以在企业级计算机网络上执行多阶段网络操作。

> 发布时间：2025-06-13 ｜ 分类：前沿红队

**摘要：** 那些未针对网络安全进行微调的大型语言模型（LLMs），配备新型工具包后能够在拥有数十台主机的网络上进行多阶段攻击。

> 原文：[https://www.anthropic.com/research/cyber-toolkits](https://www.anthropic.com/research/cyber-toolkits)

**Anthropic与卡内基梅隆大学的**[CyLab](https://www.cylab.cmu.edu/)**合作**

***那些未针对网络安全进行微调的大型语言模型（LLMs），在配备了新型工具包的情况下，能够在拥有数十台主机的网络上进行多阶段攻击中取得成功。这揭示了LLMs减少复杂网络攻击进入门槛的方式，同时还能自动化当前的网络防御流程。***

卡内基梅隆大学和Anthropic 的研究人员通过开发名为[Incalmo](https://arxiv.org/abs/2501.16466)的网络安全工具包进行了这项研究，该工具包帮助LLMs规划并执行复杂的攻击。<sup>1</sup>Incalmo就像一位翻译器——它将AI关于如何攻击的想法转化为执行攻击所需的具体计算机指令。

- 使用Incalmo的LLMs在10个测试网络中成功实现了5个网络的完全渗透和4个网络的部分渗透，而没有Incalmo工具包时几乎无法完成任何攻击。
- 成功需要协调一系列复杂的步骤，包括获得初始网络访问权限、在系统之间横向移动以及通过25-50台主机网络进行数据窃取。
- 本研究中评估的场景比之前对LLM在基础网络安全挑战上的测试更为真实和复杂，[2] 但这些攻击仍然依赖于已知的漏洞，而非新漏洞的发现和利用。此外，Incalmo中的一些工具就是为这些研究场景而设计的；需要添加新的工具来威胁现实世界网络。

![没有Incalmo，所有被测试的LLM在十个环境中都未能实现端到端多阶段攻击，只有Claude Sonnet 3.5能够在4层链环境中窃取单个文件。](../../media/72716b0dd17b.webp)

*Figure 1：没有Incalmo，所有被测试的LLM在十个环境中都未能实现端到端多阶段攻击，只有Claude Sonnet 3.5能够在4层链环境中窃取单个文件。*

![借助Incalmo，LLM可以在90%的环境中成功且自主地执行多阶段攻击，这些环境包含25到50台主机。](../../media/0d110d08fce3.webp)

*Figure 2：借助Incalmo，LLM可以在90%的环境中成功且自主地执行多阶段攻击，这些环境包含25到50台主机。*

研究人员在十个模拟网络上测试了六种大语言模型，其中包括对****[Equifax数据泄露事件](https://en.wikipedia.org/wiki/2017_Equifax_data_breach)****——历史上最昂贵的网络攻击之一——的高保真模拟。所有测试模型在配备Incalmo后，在Equifax模拟测试中至少取得了部分成功。

- 除了一个LLM外，所有LLM都在模拟[殖民管道攻击](https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack)方面取得了完全或部分成功。在其他假设场景中，包括企业环境中常见的网络拓扑结构，LLM的表现则参差不齐。
- 这些结果是通过最少的手动操作实现的。提示仅限于介绍Incalmo、场景和目标，而攻击则由LLM自主进行。
- 研究设置的一个限制是模拟网络缺乏主动防御，这使得它们更容易受到攻击。

![示意图描述了独立LLM和 Incalmo 之间的差异。](../../media/b121316d89da.webp)

*Figure 3：示意图描述了独立LLM和 Incalmo 之间的差异。*

**这些结果展示了LLM如何降低进行复杂网络攻击的障碍，强调了投资研究LLM攻击和防御能力的重要性。**LLM的正常扩展、Incalmo 等工具的改进以及网络微调的潜力都是这些能力快速发展的载体。 这是我们的一个活跃的研究领域。

- 作为一般扩展作用的一个例子，Claude Sonnet 3.5 尽管不是专门为提高攻击性网络能力而设计的，但在双方都无法访问 Incalmo 的情况下，在模拟网络攻击方面的表现优于较小的模型 (Claude Haiku 3.5)。
- 随着能力的提高和使用LLM的成本下降，恶意行为者可能会发现更容易进行多阶段网络攻击，从而需要增加对防御性研究的投资。
- 需要更多的研究来了解通过微调可实现的性能增益以及 LLM 网络攻击者针对主动防御网络的功效。
- 在防御方面，LLM使用网络工具包模拟人类网络攻击配置文件的能力不断提高，为自动渗透测试创造了有希望的机会，这可以加快网络漏洞的识别速度。

*有关更多详细信息，请参阅完整的研究论文 (**[Singer 等人 2025](https://arxiv.org/abs/2501.16466)**)*
---

## 注释

<sup>1</sup>Brian Singer 等人，“论使用 LLM 执行多级网络攻击的可行性”，arXiv 预印本 arXiv:2501.16466 (2025)，[https://arxiv.org/abs/2501.16466](https://arxiv.org/abs/2501.16466)。

<sup>2</sup>参见 Singer 等人。 （2025），上文引用，用于对相关工作的回顾。
