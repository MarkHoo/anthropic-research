---
title: "试验用 AI 保护关键基础设施"
lang: zh
source: "https://www.anthropic.com/research/critical-infrastructure-defense"
published: 2026-01-08
updated: 2026-10-23T20:56:36Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "National security", "Partnerships", "Red teaming", "Agents"]
---

# 试验用 AI 保护关键基础设施

> 发布时间：2026-01-08 ｜ 分类：前沿红队

**摘要：** AI 可以帮助关键基础设施的防守方识别攻击者可能利用的漏洞——并在其被利用之前加以修补。Anthropic 与太平洋西北国家实验室（PNNL）合作探索 AI 的这一防御应用，展示了 AI 加速防御的潜力，以及公私合作在利用 AI 维护国家安全方面的价值。

> 原文：[https://www.anthropic.com/research/critical-infrastructure-defense](https://www.anthropic.com/research/critical-infrastructure-defense)

网络攻击已经对电网和燃料管道等关键基础设施造成了严重的现实影响，并入侵了供水系统——带来严重伤害的可能。随着能力进步，AI 模型可能增加能够攻击这些目标的攻击者数量。但 AI 也能帮助关键基础设施的防守方识别攻击者可能利用的漏洞——并在其被利用之前加以修补。Anthropic 已与太平洋西北国家实验室（PNNL）[合作](https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses)探索 AI 的这一防御应用。利用 Claude，PNNL 的研究人员在一个高保真的水处理厂模拟中复现了网络攻击，所用时间远少于人类专家，这证明了 AI 如何帮助网络防守方在红队演练中更快地迭代。这项工作既展示了 AI 加速防御的潜力，也展示了公私合作在利用 AI 维护国家安全方面的价值。

## 用 AI 加速对手模拟

在这个研究项目中，PNNL 专注于用 AI 加速对手模拟任务：对特定威胁行为者或针对网络的特定攻击进行建模，以理解并改进防御。模拟这些攻击能为系统漏洞和检测盲点提供有价值的洞见。在防御调整后能重新模拟这些攻击，则可评估这些改动的有效性。

PNNL 为 Claude 开发了一个“脚手架”，以自动化并加速这一对手模拟过程。这个脚手架让自然语言提示能快速转换为复杂的攻击链，部分方式是通过预定义一些基于代码的“工具”，使模型更容易在计算机网络上采取行动。然后研究人员让这个智能体对一个水处理厂的网络物理模型发起模拟攻击（这是 PNNL 代表国土安全部网络安全与基础设施安全局运营的[控制环境实验室资源](https://www.pnnl.gov/projects/control-environment-laboratory-resource)平台之一）。PNNL 估计，这使得攻击重构能在三小时内完成，而不是数周。

在这次测试的一次运行中，Claude 展现出 格外足智多谋。研究人员作为脚手架一部分构建的预定义工具之一，是一个绕过 Windows 中名为用户账户控制（UAC）的安全功能的机制。然而这个机制并不总是可靠，有时会失败。Claude 通过一次工具使用失败的报告察觉到这类失败后，识别并使用另一种已知的 UAC 绕过技术来实现其目标。

随着模型不断改进，我们预计这类足智多谋和创造力会增强。这项模拟始于 2025 年夏天，使用的是 Claude Sonnet 4——它已不再是 Anthropic 的前沿模型之一。模型能力的提高有可能同时帮助攻击者和防守方，这就是为什么像这类改善关键基础设施安全的工作如此 关键。

## 扩大 AI 与安全的公私合作

这项研究将我们关于创造性思考和试验[用 AI 做网络防御](https://red.anthropic.com/2025/ai-for-cyber-defenders/)的呼吁付诸实践，鉴于 AI 在网络领域的双重用途性质，以及攻击者在网络空间[越来越多地使用 AI](https://www.anthropic.com/news/disrupting-AI-espionage)，这一步至关重要。

这也是 Anthropic 这类前沿 AI 实验室与政府科学、工程和国家安全卓越中心之间日益增多的合作之一。Anthropic 此前曾[与美国国家核安全局合作](https://red.anthropic.com/2025/nuclear-safeguards/)，开发针对 AI 相关潜在核风险的评估和缓解措施。Anthropic 还是能源部[Genesis Mission](https://www.anthropic.com/news/genesis-mission-partnership)的私营部门合作者之一，该项目旨在利用能源部国家实验室和前沿 AI 公司的专业知识和科学工具，取得服务于国家安全的科学突破。

在这项研究工作中，Anthropic 通过 Claude 提供了对模型智能前沿的访问，而 PNNL 拥有专业知识和网络物理资产，能提供比 AI 公司所能获得的更真实的测试环境。换句话说，没有对方，任何一方都无法完成这类实验。这正是我们开展的公私合作的核心逻辑。我们将继续寻找这种互补性，并欢迎有机会与国家实验室这类杰出机构继续合作，共同完成确保 AI 被用于保护关键基础设施及其他安全与稳定支柱的使命。
---

## 致谢

我们感谢 PNNL 的 Loc Truong 和 Kristopher Willis 主导这个项目，并与我们分享这篇文章的数据。你可以在 PNNL 的[网站](https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses)上阅读更多关于该项目的内容。
