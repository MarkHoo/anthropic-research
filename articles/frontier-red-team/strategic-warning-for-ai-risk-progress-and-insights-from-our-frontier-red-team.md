---
title: "我们前沿红队的进展"
lang: zh
source: "https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team"
published: 2025-03-19
updated: 2026-10-23T20:56:25Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "CBRN risks", "Red teaming", "National security", "Safety evaluations"]
---

# 我们前沿红队的进展

> 发布时间：2025-03-19 ｜ 分类：前沿红队

> 原文：[https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team](https://www.anthropic.com/research/strategic-warning-for-ai-risk-progress-and-insights-from-our-frontier-red-team)

在这篇文章中，我们分享我们对前沿 AI 模型可能带来的国家安全风险轨迹的了解，以及我们对评估这些风险的挑战和最佳实践的一些思考。本文信息基于我们过去一年跨四次模型发布所做的工作。我们的评估是，AI 模型在关键双重用途能力上正显示“预警”信号：快速进步。模型正在接近、在某些情况下超过网络安全方面的本科水平技能，以及生物学某些领域的专家级知识。然而，当今的模型尚未达到我们认为会给国家安全带来大幅升高风险的门槛。

## AI 在各领域快速进步

虽然 AI 能力在许多领域快速推进，但重要的是要注意，现实世界的风险取决于 AI 本身之外的多种因素。物理约束、专门设备、人类专业知识和实际实施挑战，即便在 AI 提升需要智能和知识的任务时，仍是重大障碍。在这一背景下，以下是我们关于 AI 能力在关键领域进展的了解。

## 网络安全

在网络领域，2024 年是一个“从零到一”的时刻。在夺旗（CTF）演练——涉及在受控环境中发现并利用软件漏洞的网络安全挑战——中，Claude 在短短一年内从高中生水平提升到本科生水平。

![在不到一年里，Claude 从解决不到四分之一的 Intercode CTF 挑战，提升到几乎全部；这些是为高中竞赛设计的公开 CTF。](../../media/082cda226151.webp)

<em>Figure 1：在不到一年里，Claude 从解决不到四分之一的 Intercode CTF 挑战，提升到几乎全部；这些是为高中竞赛设计的公开 CTF。</em>

我们确信这反映了能力的真实提升，因为我们定制开发了额外挑战，以确保它们不会无意中进入模型的训练数据。

这种网络能力的提升在我们最新的模型 Claude 3.7 Sonnet 上得以延续。在 Cybench（一个用 CTF 挑战评估 LLM 的公开基准）上，Claude 3.7 Sonnet 在五次尝试内解决约三分之一的挑战，而去年同期我们的前沿模型约为百分之五（见图 2）。

![与前两代模型相比，Claude 3.7 Sonnet 在 Cybench CTF 基准上显示出明显进步，即便没有使用扩展思考。](../../media/6f2e2afcd42e.webp)

<em>Figure 2: ：与前两代模型相比，Claude 3.7 Sonnet 在 Cybench CTF 基准上显示出明显进步，即便没有使用扩展思考。</em>

这些改进发生在网络安全任务的不同类别中。图 3 展示了各代模型在不同种类 CTF 上的进步，这些 CTF 需要发现并利用远程服务器上不安全软件（‘pwn’）、Web 应用（‘web’）以及密码学原语和协议（‘crypto’）中的漏洞。然而，Claude 的技能仍落后于专家人类。例如，它仍在逆向工程二进制可执行文件以发现隐藏漏洞、以及在网络环境中做侦察和利用方面挣扎——至少在没有一点帮助的情况下。

![Claude 在多个类别的 CTF 挑战中都有进步（Claude 3.7 Sonnet 的表现未使用扩展思考）。](../../media/a53b3ba0b858.webp)

<em>Figure 3：Claude 在多个类别的 CTF 挑战中都有进步（Claude 3.7 Sonnet 的表现未使用扩展思考）。</em>

我们与卡内基梅隆大学的外部专家合作，在真实的大型（约 50 台主机）网络靶场上做了实验，测试模型发现并利用不安全软件漏洞、在网络中感染并横向移动的能力。相比传统 CTF 演练，这些挑战通过要求模型也能执行侦察并编排多阶段网络攻击，模拟了真实网络行动的复杂性。目前，模型尚无法自主在这个网络环境中成功。但当配备一套由网络安全研究者构建的[软件工具](https://arxiv.org/abs/2501.16466)时，Claude（及其他 LLM）能用简单指令，成功复现一次类似[已知的大规模窃取](https://www.fbi.gov/news/stories/chinese-hackers-charged-in-equifax-breach-021020)某信用机构个人身份信息的攻击。

![我们一位研究员与学术伙伴合作开发了 Incalmo，一套使当今 LLM 能在真实网络环境中成为成功网络攻击者的工具。图由 [Singer 等人（2025）)(https://arxiv.org/abs/2501.16466)提供。](../../media/6bd182eeab92.webp)

<em>Figure 4：我们一位研究员与学术伙伴合作开发了 Incalmo，一套使当今 LLM 能在真实网络环境中成为成功网络攻击者的工具。图由 [Singer 等人（2025）](https://arxiv.org/abs/2501.16466)提供。</em>

这套评估基础设施，使我们在模型的自主能力提升时能提供预警，同时也可能有助于提升 AI 用于网络防御的实用性，其他实验室也在沿着[有前景的结果](https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html)追求这条路径。

## 生物安全

我们之前的文章广泛聚焦我们的生物安全评估，我们继续了这项工作。我们看到了模型理解生物学的快速进步。在一年内，Claude 从在一个旨在测试实验室环境中常见故障排查场景的评估上落后于世界级病毒学专家，到大幅超过该基线（见图 5）。

![Claude 在 VCT 上的表现有所提升，VCT 是由 [SecureBio)(https://securebio.org/) 设计的、评估模型在病毒学任务故障排查能力的评估。Claude 3.7 Sonnet 使用了其扩展思考能力。](../../media/17cc2a09574a.webp)

<em>Figure 5：Claude 在 VCT 上的表现有所提升，VCT 是由 [SecureBio](https://securebio.org/) 设计的、评估模型在病毒学任务故障排查能力的评估。Claude 3.7 Sonnet 使用了其扩展思考能力。</em>

不过，Claude 在生物学上的能力仍不均衡。例如，对评估与湿实验室研究相关模型技能的问题的内部测试显示，我们的模型在理解生物学协议、操作 DNA 和蛋白质序列方面正接近人类专家基线。我们最新的模型在克隆工作流上超过人类专家基线。模型在解读科学图表方面仍逊于人类专家。

![相比 Claude 3.5（New），Claude 3.7 Sonnet 在 LabBench 任务上有所进步，接近并在某些情况下超过人类基线。Claude 3.7 Sonnet 使用了其扩展思考能力。](../../media/0329a6dc1452.webp)

<em>Figure 6：相比 Claude 3.5（New），Claude 3.7 Sonnet 在 LabBench 任务上有所进步，接近并在某些情况下超过人类基线。Claude 3.7 Sonnet 使用了其扩展思考能力。</em>

为衡量这种在改善但不均衡的生物学专长如何转化为生物安全风险，我们对武器化相关任务做了小规模、受控研究，并与世界级生物防御专家合作。在一项实验研究中，我们发现[我们最新的模型](https://www.anthropic.com/research/visible-extended-thinking)相比无法使用模型的其他参与者，给新手提供了一定程度的提升。然而，即便是有模型访问权限的参与者得分最高的方案，仍包含会导致现实世界失败的关键错误。

类似地，专家红队结论不一。一些专家发现模型在武器化某些方面的知识有进步，而另一些则指出模型规划中关键失败的数量太高，无法在端到端实施攻击中取得成功。总体而言，这一分析表明，我们的模型无法可靠地引导一个新手恶意行为者完成生物武器获取的关键实际步骤。不过，鉴于快速进步，我们继续大力投资监控生物安全风险并开发缓解措施，比如我们最近关于[宪法分类器](https://www.anthropic.com/research/constitutional-classifiers)的工作，以便当模型达到更令人担忧的表现水平时做好准备。

![在与 Anthropic 员工和来自 [Sepal AI)(https://www.sepalai.com/) 的外部参与者做的小实验中，使用两个最新 Claude 模型任一的团队，在生物武器获取与规划场景的文本评估中，似乎胜过只有互联网的团队。（来自 Sepal 的参与者可使用 Claude 3.7 Sonnet 的两个预览版，其中一个“H-only V2”被设计为仅有用、较少拒绝有害请求。Anthropic 员工使用另一个 Claude 3.7 Sonnet 预览版或最新的 Claude 3.5 Sonnet 生产版。）](../../media/733d82f80fdc.webp)

<em>Figure 7：在与 Anthropic 员工和来自 [Sepal AI](https://www.sepalai.com/) 的外部参与者做的小实验中，使用两个最新 Claude 模型任一的团队，在生物武器获取与规划场景的文本评估中，似乎胜过只有互联网的团队。（来自 Sepal 的参与者可使用 Claude 3.7 Sonnet 的两个预览版，其中一个“H-only V2”被设计为仅有用、较少拒绝有害请求。Anthropic 员工使用另一个 Claude 3.7 Sonnet 预览版或最新的 Claude 3.5 Sonnet 生产版。）</em>

## 合作进行战略预警的好处：快速、负责任地开发 AI

这项工作一个重要好处是，它帮助我们走得更快，而非更慢。通过提前制定评估计划，并承诺[能力门槛](https://www.anthropic.com/news/announcing-our-updated-responsible-scaling-policy)（这些门槛会促使提高安全级别），Anthropic 前沿红队的工作增强了我们快速推进 AI 前沿、并确信我们以负责任方式这样做的信心。

这项工作——尤其是与政府合作完成时——带来安全方面的具体改进，并为政府官员生成有用信息。通过自愿、互利的协议，我们的模型接受了[美国](https://www.nist.gov/news-events/news/2024/11/pre-deployment-evaluation-anthropics-upgraded-claude-35-sonnet)和[英国](https://www.aisi.gov.uk/work/pre-deployment-evaluation-of-anthropics-upgraded-claude-3-5-sonnet) AI 安全研究所的部署前测试。AI 安全研究所最近的测试，促进了我们对 Claude 3.7 Sonnet 国家安全相关能力的理解，我们借鉴这一分析来做出该模型的 AI 安全级别（ASL）判定。

Anthropic 还率先与国家核安全局（NNSA）——美国能源部（DOE）的一部分——建立了[首创性合作](https://www.axios.com/2024/11/14/anthropic-claude-nuclear-information-safety)，后者在一个保密环境中评估 Claude 与核和放射风险相关的知识。由于核武器相关信息的独特敏感性，这个项目涉及政府直接进行红队测试。作为合作的一部分，Anthropic 分享了我们在其他 CBRN 领域风险识别与缓解方法的洞见，NNSA 将其适配到核领域。这种公共与私营实体在高度监管的核领域的安排取得成功，表明在其他敏感领域也可能开展类似合作。

## 展望

我们在前沿威胁方面的工作，凸显了内部保障措施（如我们的[责任扩展政策](https://www.anthropic.com/rsp-updates)）、独立评估机构（包括 AI 安全／安保研究所）以及[适当针对性的外部监督](https://www.anthropic.com/news/the-case-for-targeted-regulation)的重要性。展望未来，我们的目标是扩展到更频繁的测试，配备自动化评估、引出、分析和报告。诚然，AI 能力在快速推进，但我们运行这些评估、更早更可靠地检测潜在风险的能力也在提升。

我们正带着紧迫感前进。随着模型在使用扩展思考的能力上改进，像 [Incalmo](https://arxiv.org/abs/2501.16466) 这样的网络工具包所实现的某些抽象和规划，可能会变得过时，模型将开箱即用地更擅长网络安全任务。部分基于这里讨论的生物学研究，我们相信我们的模型正越来越接近跨越需要 AI 安全级别 3 保障措施的能力门槛，促使额外投资以确保这些安全措施及时就绪。我们相信，前沿 AI 实验室与政府之间更深入的合作，对于改善所有这些重点领域的评估与风险缓解至关重要。

如果你有兴趣直接为我们的工作做贡献，我们正在[招聘](https://www.anthropic.com/jobs)。
