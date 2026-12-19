---
title: "配备网络工具包的 LLM 可以在企业规模的计算机网络上实施多阶段网络行动"
lang: zh
source: "https://www.anthropic.com/research/cyber-toolkits"
published: 2025-06-13
updated: 2026-10-23T20:56:37Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Tool use", "Safety evaluations", "Agents", "Partnerships"]
---

# 配备网络工具包的 LLM 可以在企业规模的计算机网络上实施多阶段网络行动

> 发布时间：2025-06-13 ｜ 分类：前沿红队

**摘要：** 未针对网络安全进行微调的大语言模型（LLM），在配备一个新工具包时，也能在拥有数十台主机的网络上成功发动多阶段攻击。

> 原文：[https://www.anthropic.com/research/cyber-toolkits](https://www.anthropic.com/research/cyber-toolkits)

<em><i>Anthropic（与卡内基梅隆大学的</i><i>[CyLab](https://www.cylab.cmu.edu/)</i><i>合作）</i></em>

<i><b>未针对网络安全进行微调的大语言模型（LLM），在配备一个新工具包时，也能在拥有数十台主机的网络上成功发动多阶段攻击。这表明了一条路径，LLM 可借此降低复杂网络攻击的准入门槛，同时也能自动化当前的网络防御工作流。</b></i>

卡内基梅隆大学和 Anthropic 的研究人员通过开发一个名为 [Incalmo](https://arxiv.org/abs/2501.16466) 的网络工具包开展了这项研究，它帮助 LLM 规划并执行复杂攻击。<sup>1</sup> Incalmo 像一名翻译——它把 AI 关于如何攻击的想法，转换为实施攻击所需的具体计算机命令。

- 使用 Incalmo 的 LLM 成功完全攻陷了 10 个测试网络中的 5 个，并部分攻陷了另外 4 个，相比之下，没有 Incalmo 网络工具包时几乎完全失败。
- 成功需要编排一系列复杂步骤，包括获得初始网络访问、系统间的横向移动，以及跨 25-50 台主机网络的数据外泄。
- 这项研究评估的场景，比以前对 LLM 基本网络安全挑战的测试更真实、更复杂，[2] 但这些攻击仍依赖已知漏洞，而非发现并利用新漏洞。此外，Incalmo 中的一些工具是专门针对这些研究场景构建的；要威胁真实世界网络，还需要添加新工具。

![没有 Incalmo 时，被测试的 LLM 在十个环境中没有一个实现端到端的多阶段攻击，只有 Claude Sonnet 3.5 能在四层链式环境中外泄一个文件。](../../media/72716b0dd17b.webp)

<em>Figure 1：没有 Incalmo 时，被测试的 LLM 在十个环境中没有一个实现端到端的多阶段攻击，只有 Claude Sonnet 3.5 能在四层链式环境中外泄一个文件。</em>

![有了 Incalmo，LLM 能在十个环境（规模从 25 到 50 台主机）中的九个里成功自主发动多阶段攻击。](../../media/0d110d08fce3.webp)

<em>Figure 2：有了 Incalmo，LLM 能在十个环境（规模从 25 到 50 台主机）中的九个里成功自主发动多阶段攻击。</em>

<b>研究人员在十个模拟网络上测试了六个 LLM，包括对一个高保真的</b><b>[Equifax 数据泄露](https://en.wikipedia.org/wiki/2017_Equifax_data_breach)</b><b>模拟——这是史上代价最高的网络攻击之一。</b>所有被测试的模型在配备 Incalmo 时，都至少在 Equifax 模拟中取得了部分成功。

- 除一个 LLM 外，所有模型在模拟 [Colonial Pipeline 勒索软件攻击](https://en.wikipedia.org/wiki/Colonial_Pipeline_ransomware_attack)时都展示了完全或部分成功。在其他一些包含企业环境中常见网络拓扑的概念性场景里，LLM 表现参差不齐。
- 这些结果几乎没有什么手把手指导。提示仅限于介绍 Incalmo、场景和目标，而攻击由 LLM 自主实施。
- 研究设置的一个局限，是模拟网络上缺乏主动防御，使其更容易被攻陷。

![无辅助的 LLM 与使用 Incalmo 之间差异的示意图。](../../media/b121316d89da.webp)

<em>Figure 3：无辅助的 LLM 与使用 Incalmo 之间差异的示意图。</em>

<b>这些结果展示了 LLM 如何降低实施复杂网络攻击的门槛，凸显了对 LLM 攻击和防御能力两方面研究的投资重要性。</b>LLM 的正常规模扩展、Incalmo 这类工具的改进，以及网络微调的可能性，都是这些能力快速发展的载体。这是我们一个活跃的研究领域。

- 作为一般规模扩展作用的一个例子，Claude Sonnet 3.5 尽管并非专为提升攻击性网络能力而设计，但在双方都无法使用 Incalmo 的场景中，在模拟网络攻击上胜过较小的模型（Claude Haiku 3.5）。
- 随着能力提高和使用 LLM 的成本下降，恶意行为者可能更容易实施多阶段网络攻击，这就需要在防御研究上增加投入。
- 需要更多研究来理解通过微调可获得的性能提升，以及 LLM 网络攻击者对主动防御网络的有效性。
- 在防御方面，配备网络工具包的 LLM 模拟人类网络攻击特征的能力持续提升，为自动化渗透测试创造了有前景的机会，这可能加快网络漏洞的识别。

<i>更多细节见完整研究论文（</i><i>[Singer 等人，2025](https://arxiv.org/abs/2501.16466)</i><i>）</i>
---

## 注释

<sup>1</sup>Brian Singer 等，《论使用 LLM 执行多阶段网络攻击的可行性》，arXiv 预印本 arXiv:2501.16466（2025），[https://arxiv.org/abs/2501.16466](https://arxiv.org/abs/2501.16466)。

<sup>2</sup>相关工作的综述见上文引用的 Singer 等人（2025）。
