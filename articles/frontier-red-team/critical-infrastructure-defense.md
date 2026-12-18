---
title: "试验人工智能来保护关键基础设施"
lang: zh
source: "https://www.anthropic.com/research/critical-infrastructure-defense"
published: 2026-01-08
updated: 2026-10-23T20:56:36Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "National security", "Partnerships", "Red teaming", "Agents"]
---

# 试验人工智能来保护关键基础设施

> 发布时间：2026-01-08 ｜ 分类：前沿红队

**摘要：** 人工智能可以帮助关键基础设施的防御者识别攻击者可能利用的漏洞，并在它们被利用之前将其关闭。 Anthropic 与太平洋西北国家实验室 (PNNL) 合作探索人工智能的这种防御应用，展示了人工智能加速防御的潜力以及公私合作伙伴关系在利用人工智能促进国家安全方面的价值。

> 原文：[https://www.anthropic.com/research/critical-infrastructure-defense](https://www.anthropic.com/research/critical-infrastructure-defense)

网络攻击对电网和燃料管道等关键基础设施产生了严重的现实影响，并破坏了供水系统，从而可能造成严重损害。随着能力的进步，人工智能模型可能会增加能够攻击这些目标的攻击者数量。但人工智能还可以帮助关键基础设施的防御者识别攻击者可能利用的漏洞，并在它们被利用之前将其关闭。 Anthropic 与太平洋西北国家实验室 (PNNL) [合作](https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses)，探索人工智能的这种防御性应用。 PNNL 研究人员利用 Claude，对水处理厂的高保真模拟进行了网络攻击，所需时间远少于人类专家，这为人工智能如何帮助网络防御者更快地迭代红队演习提供了概念证明。 这项工作展示了人工智能加速防御的潜力以及公私合作伙伴关系在利用人工智能促进国家安全方面的价值。

## 使用人工智能加速对手模拟

在这个研究项目中，PNNL 专注于使用人工智能来加速对手模拟的任务：对特定的威胁行为者或针对网络的特定攻击进行建模，以了解和改进防御。模拟这些攻击可以提供对系统漏洞和检测盲点的宝贵见解。在防御调整后能够再次重新模拟这些攻击，可以评估这些变化的有效性。

PNNL 为 Claude 开发了一个“支架”，以自动化并加速对手模拟的过程。该支架允许自然语言提示快速转换为复杂的攻击链，部分是通过预先定义一些基于代码的“工具”来允许模型更轻松地在计算机网络上采取行动。然后，研究人员要求该代理模拟针对水处理厂网络物理模型的攻击（PNNL 代表国土安全部网络安全和基础设施安全局运营的[控制环境实验室资源](https://www.pnnl.gov/projects/control-environment-laboratory-resource)平台之一）。 PNNL 估计，这使得攻击重建可以在三个小时内完成，而不是几周。

在其中一次测试中，Claude表现出了非凡的足智多谋。研究人员作为支架的一部分构建的预定义工具之一是一种绕过 Windows 中名为用户帐户控制 (UAC) 的安全功能的机制。然而，这种机制并不总是可靠，有时会失败。通过尝试使用其工具失败的报告，Claude 察觉到其中一个失败，因此识别并使用了一种不同的、已知的 UAC 旁路技术来实现其目标。

随着模型的不断改进，我们预计这种足智多谋和创造力将会增加。这个模拟从 2025 年夏天开始，使用了 Claude Sonnet 4——它不再是 Anthropic 的前沿模型之一。模型功能的改进有可能为攻击者和防御者提供帮助，这就是为什么像这样的工作来提高关键基础设施的安全性是如此重要。

## 扩大人工智能和安全领域的公私合作伙伴关系

这项研究将我们对使用[人工智能进行网络防御](https://red.anthropic.com/2025/ai-for-cyber-defenders/)的创造性思维和实验的呼吁付诸实践，考虑到人工智能在网络领域的双重用途以及[攻击者在网络空间中使用人工智能](https://www.anthropic.com/news/disrupting-AI-espionage)的增加，这一步骤至关重要。

这也是越来越多的前沿人工智能实验室与科学、工程及国家安全领域的卓越中心之间的合作案例。Anthropic之前曾与美国国家核安全局合作[开发针对人工智能可能带来的核风险的评估与缓解措施](https://red.anthropic.com/2025/nuclear-safeguards/)。Anthropic还是能源部[ Genesis任务](https://www.anthropic.com/news/genesis-mission-partnership)中的私营部门合作伙伴之一，该任务旨在利用能源部国家实验室和前沿人工智能公司的专业知识和科学工具，为国家安全事业取得科学突破。

在这项研究工作中，Anthropic通过Claude提供了模型智能的前沿技术，而PNNL则拥有专业知识和网络物理资产，能够打造比AI公司所能获得的更真实的测试环境。换句话说，没有另一方，任何一方都无法进行此类实验。这就是我们所实施的公私合作的核心逻辑。我们将继续寻找这些互补性，并欢迎有机会与像国家实验室这样的杰出机构合作，共同实现我们的目标：利用人工智能保护关键基础设施及其他安全与稳定支柱。
---

## 致谢

我们感谢PNNL的Loc Truong和Kristopher Willis领导这个项目，并为我们撰写这篇报道分享了数据。您可以在PNNL的[网站](https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses)上阅读更多关于该项目的信息。
