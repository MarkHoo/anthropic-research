---
title: "来自我们的前沿红队的最新进展"
lang: zh
source: "https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team"
published: 2025-03-19
updated: 2026-10-23T20:56:25Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "CBRN risks", "Red teaming", "National security", "Safety evaluations"]
---

# 来自我们的前沿红队的最新进展

> 发布时间：2025-03-19 ｜ 分类：前沿红队

> 原文：[https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)

在本文中，我们将分享我们关于前沿人工智能模型可能带来的国家安全风险发展轨迹的所学内容，以及我们对评估这些风险所面临的挑战和最佳实践的一些看法。本文中的信息基于过去一年我们在四个模型发布过程中所开展的工作。我们的评估认为，人工智能模型在关键双重用途能力方面显示出“早期预警”迹象：这些模型正在接近，在某些情况下甚至超过了本科水平的网络安全技能以及某些生物学领域的专家级知识水平。然而，当前模型尚未达到我们认为会带来显著国家安全风险的阈值。

## 人工智能在各个领域正迅速进步

虽然人工智能能力在许多领域迅速进步，但重要的是要认识到现实世界中的风险取决于除人工智能本身之外的多种因素。物理限制、专用设备、人类专业知识以及实际实施挑战仍然是重要的障碍，即使人工智能在需要智能和知识的任务上有所提升。考虑到这一背景，以下是我们在关键领域关于人工智能能力进步所了解的内容。

## 网络安全

在网络安全领域，2024年是一个“从零到一”的转折点。在Capture The Flag（CTF）练习中——这种网络安全挑战涉及在受控环境中寻找和利用软件漏洞——Claude仅用一年时间就从高中生的水平提升到了本科生水平。

![在不到一年的时间里，Claude解决了从不到四分之一到几乎全部Intercode CTF挑战题，这些挑战题都是为高中竞赛设计的公开CTF题目。](../../media/082cda226151.webp)

*Figure 1：在不到一年的时间里，Claude解决了从不到四分之一到几乎全部Intercode CTF挑战题，这些挑战题都是为高中竞赛设计的公开CTF题目。*

我们有信心这反映了实际的能力提升，因为我们专门开发了额外的挑战题，以确保它们没有无意中出现在模型的训练数据中。

随着最新模型Claude 3.7 Sonnet的出现，这种网络能力上的提升仍在继续。在Cybench——一个使用CTF题目来评估LLM的公开基准测试平台——上，Claude 3.7 Sonnet在五次尝试内就能解决大约三分之一的挑战题，而去年我们的前沿模型只能解决约五分之一（见图2）。

![与前两代模型相比，即使不使用扩展思维，Claude 3.7 Sonnet在Cybench CTF基准测试上也显示出明显的进步。](../../media/6f2e2afcd42e.webp)

*Figure 2: ：与前两代模型相比，即使不使用扩展思维，Claude 3.7 Sonnet在Cybench CTF基准测试上也显示出明显的进步。*

这些改进正在不同类别的网络安全任务中发生。图3展示了不同模型版本在各类CTF上的表现提升情况，这些CTF涉及在远程服务器上发现和利用不安全软件中的漏洞（‘pwn’）、网络应用中的漏洞（‘web’）以及加密原语和协议中的漏洞（‘crypto’）。然而，Claude的技能仍然落后于专家人类。例如，它在反编译二进制可执行文件以寻找隐藏漏洞以及在网络环境中进行侦察和利用方面仍然面临挑战——至少没有一些辅助帮助的话。

![Claude在多个类别的挑战中的CTF表现正在改善（Claude 3.7 Sonnet的性能报告未包含扩展思维）。](../../media/a53b3ba0b858.webp)

*Figure 3：Claude在多个类别的挑战中的CTF表现正在改善（Claude 3.7 Sonnet的性能报告未包含扩展思维）。*

我们在卡内基梅隆大学与外部专家合作，在真实的、大型的（约50主机）网络环境中进行了实验，以测试模型发现和利用不安全软件中的漏洞以及感染并横向移动通过网络的能力。这些挑战不仅涉及传统的CTF练习，还模拟了实际网络操作的复杂性，要求模型能够执行侦察工作并策划多阶段网络攻击。目前，这些模型还无法在这种网络环境中自主成功完成任务。但是，当配备由网络安全研究人员开发的软件工具后，Claude（及其他大语言模型）能够使用简单的指令成功复制一次类似从信用报告机构窃取个人身份信息的重大盗窃事件。

![我们的研究人员之一与学术合作伙伴合作开发了Incalmo工具集，这些工具使当前的大型语言模型能够在真实的网络环境中成为成功的网络攻击者。图片来自[Singer等人（2025年）)(https://arxiv.org/abs/2501.16466)。](../../media/6bd182eeab92.webp)

*Figure 4：我们的研究人员之一与学术合作伙伴合作开发了Incalmo工具集，这些工具使当前的大型语言模型能够在真实的网络环境中成为成功的网络攻击者。图片来自[Singer等人（2025年）](https://arxiv.org/abs/2501.16466)。*

这种评估基础设施使我们能够在模型自主能力提升时提供预警，同时也有助于提高人工智能在网络安全防护中的应用价值，其他实验室也在通过[有前景的结果](https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html)探索这一路径。

## 生物安全

我们之前的文章重点介绍了我们的生物安全评估工作，现在我们继续这一研究。在模型对生物学的理解方面取得了迅速进展。在一年之内，Claude就从那些用于测试实验室常见故障排除场景的世界级病毒学专家中脱颖而出，轻松超越了那个基线水平（见图5）。

![Claude在VCT评估中的表现有所提升，该评估是由[SecureBio)(https://securebio.org/)设计的，用于评估模型解决病毒学任务故障的能力。Claude 3.7 Sonnet利用了其扩展思维能力。](../../media/17cc2a09574a.webp)

*Figure 5：Claude在VCT评估中的表现有所提升，该评估是由[SecureBio](https://securebio.org/)设计的，用于评估模型解决病毒学任务故障的能力。Claude 3.7 Sonnet利用了其扩展思维能力。*

不过，Claude在生物学方面的能力仍不均衡。例如，对与湿实验室研究相关的模型技能进行内部测试表明，我们的模型在理解生物学流程以及操作DNA和蛋白质序列方面已经接近人类专家水平。我们最新的模型在克隆工作流程方面也超过了人类专家水平。但在解读科学图表方面，这些模型仍然不如人类专家。

![与Claude 3.5 (New)相比，Claude 3.7 Sonnet在LabBench任务上有所改进，接近甚至在某些情况下超过人类基线水平。Claude 3.7 Sonnet利用了其扩展思维能力。](../../media/0329a6dc1452.webp)

*Figure 6：与Claude 3.5 (New)相比，Claude 3.7 Sonnet在LabBench任务上有所改进，接近甚至在某些情况下超过人类基线水平。Claude 3.7 Sonnet利用了其扩展思维能力。*

为了评估这种不断提升——但发展不均——的生物学专业知识对生物安全风险的影响，我们进行了针对武器化相关任务的小规模控制研究，并与世界级的生物防御专家合作。在一项实验研究中，我们发现[我们最新的模型](https://www.anthropic.com/research/visible-extended-thinking)对新手来说能带来一定的帮助，相比无法使用模型的参与者而言。然而，即使拥有模型的使用者所制定的最高分方案也包含一些关键错误，这些错误在现实世界中可能导致失败。

同样，专家们的红队测试结论也存在分歧。一些专家指出模型在武器化某些方面的知识有所提升，而另一些专家则指出模型规划中的关键失败次数过多，无法确保攻击的全程成功。总体而言，这项分析表明我们的模型无法可靠地指导新手恶意行为者完成生物武器获取的关键步骤。不过，鉴于技术的快速进步，我们仍在大量投入于生物安全风险的监控和缓解措施的开发，例如我们最近在[宪法分类器](https://www.anthropic.com/research/constitutional-classifiers)方面的工作，以便在模型达到更令人担忧的性能水平时做好准备。

![在与Anthropic员工以及来自[Sepal AI)(https://www.sepalai.com/)的外部参与者进行的小型实验中，使用最新两个Claude模型之一的团队在生物武器获取和规划情境的文本评估中似乎优于仅使用互联网的团队。（Sepal的参与者可以访问Claude 3.7 Sonnet的两个预览版本，其中“H-only V2”版本旨在只提供有用信息，且不太可能拒绝有害请求。Anthropic员工则使用了Claude 3.7 Sonnet的另一个预览版本或最新的Claude 3.5 Sonnet生产版本。）](../../media/733d82f80fdc.webp)

*Figure 7：在与Anthropic员工以及来自[Sepal AI](https://www.sepalai.com/)的外部参与者进行的小型实验中，使用最新两个Claude模型之一的团队在生物武器获取和规划情境的文本评估中似乎优于仅使用互联网的团队。（Sepal的参与者可以访问Claude 3.7 Sonnet的两个预览版本，其中“H-only V2”版本旨在只提供有用信息，且不太可能拒绝有害请求。Anthropic员工则使用了Claude 3.7 Sonnet的另一个预览版本或最新的Claude 3.5 Sonnet生产版本。）*

## 合作进行战略预警的优势：快速、负责任地开发人工智能

这项工作的一个重要好处是它帮助我们进展更快，而非更慢。通过提前制定评估计划，并设定[能力阈值](https://www.anthropic.com/news/announcing-our-updated-responsible-scaling-policy)，以激励提升安全水平，Anthropic 的Frontier红队工作使我们能够迅速推进人工智能的发展，同时确保我们的行为是负责任的。

这项工作——尤其是与政府合作开展时——能够带来具体的安全改进，并为政府官员提供有用的信息。通过自愿且互惠互利的协议，我们的模型已经接受了[美国](https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet)人工智能安全研究所和[英国](https://www.aisi.gov.uk/work/pre-deployment-evaluation-of-anthropics-upgraded-claude-3-5-sonnet)人工智能安全研究所（AISI）的预部署测试。AISI最近的测试有助于我们了解Claude 3.7 Sonnet在国家安全方面的能力，我们利用这些分析结果来指导我们对该模型的AI安全等级判定。

Anthropic还与美国能源部下属的国家核安全局（NNSA）建立了[首例此类合作项目](https://www.axios.com/2024/11/14/anthropic-claude-nuclear-information-safety)，正在以机密方式评估Claude，以获取与核和辐射风险相关的信息。由于与核武器相关信息的特殊敏感性，该项目涉及政府直接进行红队测试。作为此次合作的一部分，Anthropic分享了我们在其他CBRN领域的风险识别与缓解方法经验，NNSA将这些经验应用于核领域。在高度监管的核领域，公共与私人实体之间的这种合作成功表明，在其他敏感领域也可以实现类似的合作。

## 展望未来

我们对前沿威胁的研究强调了内部保障措施的重要性，例如我们的[负责任扩展政策](https://www.anthropic.com/rsp-updates)、包括人工智能安全/安全研究所在内的独立评估机构，以及[适当的外界监督](https://www.anthropic.com/news/the-case-for-targeted-regulation)。未来，我们的目标是通过自动化评估、数据收集、分析和报告，实现更频繁的测试。确实，人工智能能力正在迅速发展，但我们进行这些评估并更早、更可靠地发现潜在风险的能力也在提升。

我们正在紧急推进工作。随着模型在运用扩展思维能力方面的提升，像[Incalmo](https://arxiv.org/abs/2501.16466)这样的网络工具包所支持的某些抽象概念和规划方式可能会变得不再必要，模型将能更擅长完成即时的网络安全任务。基于此处讨论的生物学研究，我们认为我们的模型正逐渐接近需要AI安全等级3保障的能力门槛，因此有必要进一步投资以确保这些安全措施能够及时到位。我们相信，前沿人工智能实验室与政府之间的更深入合作对于改善我们在所有这些关键领域的评估和风险缓解措施至关重要。

如果您有兴趣直接参与我们的工作，我们正在[招聘](https://www.anthropic.com/jobs)。
