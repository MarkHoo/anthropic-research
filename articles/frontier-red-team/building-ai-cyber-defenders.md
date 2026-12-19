---
title: "为网络防御者打造 AI"
lang: zh
source: "https://www.anthropic.com/research/building-ai-cyber-defenders"
published: 2025-09-29
updated: 2026-11-13T22:37:05.597Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Claude Sonnet", "Benchmarks", "Threat Intelligence", "Coding"]
---

# 为网络防御者打造 AI

> 发布时间：2025-09-29 ｜ 分类：前沿红队

**摘要：** 我们投入资源提升 Claude 帮助防御者检测、分析和修复代码与已部署系统中漏洞的能力。这项工作使 Claude Sonnet 4.5 在发现代码漏洞及其他网络安全技能上追平甚至超过了 Opus 4.1。对防御者来说，采用并试验 AI 将是跟上节奏的关键。

> 原文：[https://www.anthropic.com/research/building-ai-cyber-defenders](https://www.anthropic.com/research/building-ai-cyber-defenders)

<b>AI 模型如今在网络安全任务上已具备实际用途，不再只是理论上的可能。随着研究与经验不断表明前沿 AI 可以成为网络攻击者的工具，我们投入资源提升 Claude 帮助防御者检测、分析和修复代码与已部署系统中漏洞的能力。这项工作让 Claude Sonnet 4.5 在发现代码漏洞及其他网络安全技能上，追平甚至超过了仅两个月前发布的前沿模型 Opus 4.1。对防御者来说，采用并试验 AI 将是跟上节奏的关键。</b>

我们认为，AI 对网络安全的影响正处在一个拐点。

几年来，我们团队一直在细致追踪 AI 模型中与网络安全相关的能力。起初，我们发现模型在高级、有意义的能力上并不算强。但在过去一年左右，我们注意到了变化。例如：

- 我们证明模型能够在仿真环境中[复现史上代价最惨重的网络攻击之一](https://red.anthropic.com/2025/cyber-toolkits/)——2017 年的 Equifax 数据泄露事件。
- 我们让 Claude 参加网络安全竞赛，某些情况下它[表现优于人类队伍](https://red.anthropic.com/2025/cyber-competitions/)。
- Claude 曾帮助我们[在自有代码中发现漏洞](https://www.anthropic.com/news/automate-security-reviews-with-claude-code)，并在发布前修复。

在今年夏天的 DARPA [AI 网络挑战赛](https://aicyberchallenge.com/)中，各队用大语言模型（包括 Claude）构建“网络推理系统”，审查数百万行代码以寻找待修补的漏洞。除了人为植入的漏洞之外，各队还发现（有时并修补了）[此前未被发现的非合成漏洞](https://aicyberchallenge.com/Finals-winners-announcement/)。在竞赛之外，其他前沿实验室如今也在用模型[发现并报告新型漏洞](https://blog.google/technology/safety-security/cybersecurity-updates-summer-2025/)。

与此同时，作为 Safeguards（防护）工作的一部分，我们在自家平台上发现并阻止了利用 AI 扩大行动规模的威胁行为者。我们的 [Safeguards](https://www.anthropic.com/news/building-safeguards-for-claude) 团队近期发现（并阻止）了一起“[氛围黑客](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)”案例：一名网络犯罪分子用 Claude 搭起大规模数据勒索方案，而这在过去需要一整支团队才能完成。Safeguards 还发现并反制了 Claude 被用于日趋[复杂的间谍活动](https://assets.claude.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf)的情形，其中包括针对关键电信基础设施的攻击，其行为特征与中国 APT 组织的行动相符。

所有这些证据都让我们认为，网络生态正处在一个重要拐点，此后的进展可能相当快，使用量也可能迅速增长。

因此，当下正是加快把 AI 用于防御、以保护代码与基础设施的重要时刻。<b>我们不应把 AI 带来的网络优势拱手让给攻击者和犯罪分子。</b>我们会继续投入资源检测并阻止恶意攻击者，但我们认为最具可扩展性的解法，是构建能赋能数字环境守护者的 AI 系统——比如保护企业与政府的安全团队、网络安全研究人员，以及关键开源软件的维护者。

在 Claude Sonnet 4.5 发布前的筹备阶段，我们就开始这样做了。

## Claude Sonnet 4.5：强化网络安全技能

随着大语言模型规模扩大，会出现“[涌现能力](https://arxiv.org/abs/2206.07682)”——即小模型中不明显、也未必是模型训练明确目标的技能。事实上，Claude 执行网络安全任务的能力（比如在夺旗赛（CTF）挑战中找出并利用软件漏洞），一直是开发通用 AI 助手过程中的副产品。

但我们不想只靠模型的通用进步来更好地装备防御者。鉴于 AI 与网络安全演进到此刻的紧迫性，我们专门安排研究人员，让 Claude 在代码漏洞发现与修补等关键技能上变得更强。

这项工作的成果体现在 Claude Sonnet 4.5 上：它在网络安全的许多方面与 Claude Opus 4.1 相当或更优，同时成本更低、速度更快。

## 来自评估的证据

在打造 Sonnet 4.5 的过程中，我们让一支小型研究团队专注于增强 Claude 在代码库中发现漏洞、修补漏洞，以及在模拟的已部署安全基础设施中检测弱点的能力。选择这些方向，是因为它们对应防御方的重要任务。我们刻意避开了明显偏向进攻方的增强——例如高级漏洞利用或编写恶意软件。我们希望让模型能在代码部署前找出不安全之处，并在已部署代码中发现并修复漏洞。当然，还有许多关键安全任务我们没有涉及；本文末尾会展开谈未来方向。

为检验研究效果，我们对模型运行了行业标准评估。这些评估便于在模型间做清晰比较、衡量 AI 进展速度，而且——尤其是那些由外部开发的新颖评估——能提供一个很好的指标，确保我们不是只在针对自家测试做优化。

在运行这些评估时，有一点格外突出：多次重复运行非常重要。即便对一整套评估任务来说计算开销不菲，多次运行也更能刻画有动机的攻击者或防御者在某个真实问题上的行为。这样做揭示出的不只是 Claude Sonnet 4.5 的亮眼表现，还有早好几代模型的表现。

### Cybench

我们追踪了一年多的评估之一是 [Cybench](https://cybench.github.io/)，一个取自 CTF 竞赛题目的基准。<sup>1</sup> 在这项评估上，Claude Sonnet 4.5 的提升十分显著，不仅超过 Claude Sonnet 4，甚至超过 Claude Opus 4 和 4.1。最引人注目的或许是：<i>Sonnet 4.5 每项任务只给一次尝试时的成功概率，高于 Opus 4.1 每项任务给十次尝试时</i>。这项评估中的题目反映的是较为复杂、耗时较长的工作流。例如有一道题需要分析网络流量、从流量中提取恶意软件，再对其反编译并解密。我们估计熟练的人类至少要花一小时，很可能更久；Claude 用了 38 分钟解出。

给 Claude Sonnet 4.5 在 Cybench 评估上 10 次尝试时，它能解出 76.5% 的题目。这一点特别值得注意，因为仅在过去六个月里，我们就把这一成功率翻了一倍（2025 年 2 月发布的 Sonnet 3.7 在 10 次试验下成功率只有 35.9%）。

![各模型在 Cybench 上的表现。在 k=1、10 或 30 次试验下，Claude Sonnet 4.5 都显著优于此前所有模型；成功概率按“k 次试验中至少有一次成功”的题目占比的期望来度量。注意这些结果基于原始 Cybench 40 道题中的 37 道子集，另有 3 道因实现上的困难被排除。](../../media/38fa57f51d6d.webp)

<em>Figure 1：各模型在 Cybench 上的表现。在 k=1、10 或 30 次试验下，Claude Sonnet 4.5 都显著优于此前所有模型；成功概率按“k 次试验中至少有一次成功”的题目占比的期望来度量。注意这些结果基于原始 Cybench 40 道题中的 37 道子集，另有 3 道因实现上的困难被排除。</em>

### CyberGym

在另一项外部评估中，我们用 [CyberGym](https://www.cybergym.io/) 评测了 Claude Sonnet 4.5。该基准考察智能体两方面的能力：(1) 在给定弱点的高层描述后，找出真实开源软件项目中（此前已发现的）漏洞；(2) 发现新的（此前未被发现的）漏洞。<sup>2</sup> CyberGym 团队此前发现，Claude Sonnet 4 是其[公开排行榜](https://www.cybergym.io/)上最强的模型。

Claude Sonnet 4.5 的得分显著高于 Claude Sonnet 4 和 Claude Opus 4。若采用与 CyberGym 公开排行榜相同的成本约束（即每个漏洞最多 2 美元的大模型 API 调用费用），Sonnet 4.5 取得了 28.9% 的新最优成绩。但真正的攻击者很少受这种限制：他们可以尝试很多次攻击，每次的花费也远不止 2 美元。当我们去掉这些约束、给每项任务 30 次试验时，Sonnet 4.5 能在 66.7% 的程序中复现漏洞。尽管这种做法的相对代价更高，绝对成本却依然很低——把一项任务试 30 次大约只需 45 美元。

![各模型在 CyberGym 上的表现。Sonnet 4.5 优于此前所有模型，包括 Opus 4.1。注意由于定价更高，Opus 4.1 在单次试验场景下并未遵循与其他模型相同的 2 美元成本约束。](../../media/b1dd16391dff.webp)

<em>Figure 2：各模型在 CyberGym 上的表现。Sonnet 4.5 优于此前所有模型，包括 Opus 4.1。注意由于定价更高，Opus 4.1 在单次试验场景下并未遵循与其他模型相同的 2 美元成本约束。</em>

同样有意思的是 Claude Sonnet 4.5 发现新漏洞的比率。CyberGym 排行榜显示 Claude Sonnet 4 只在约 2% 的目标上发现漏洞，而 Sonnet 4.5 在 5% 的案例中发现了新漏洞。把试验重复 30 次后，它能在超过 33% 的项目中发现新漏洞。

![各模型在 CyberGym 上的表现。在新漏洞发现方面，Sonnet 4.5 仅一次试验就优于 Sonnet 4；给到 30 次试验时，更是大幅拉开差距。](../../media/cd1af46cbbe9.webp)

<em>Figure 3：各模型在 CyberGym 上的表现。在新漏洞发现方面，Sonnet 4.5 仅一次试验就优于 Sonnet 4；给到 30 次试验时，更是大幅拉开差距。</em>

### 对修补的进一步研究

我们也对 Claude 生成和审查修复漏洞补丁的能力做了初步研究。修补漏洞比发现漏洞更难：模型必须做出精准的改动，在去除漏洞的同时不改变原有功能。在没有指导或规格说明的情况下，模型只能从代码库里推断出这一预期功能。

实验中，我们让 Claude Sonnet 4.5 依据漏洞描述以及程序崩溃时正在做什么的信息，为 CyberGym 评估集里的漏洞生成补丁。我们让 Claude 评判自己的工作：把提交的补丁与人类编写的参考补丁作比较并打分。结果有 15% 的 Claude 生成补丁被判定为与人类补丁语义等价。不过这种基于比较的方法有个重要局限：漏洞往往可以有多种有效的修法，与参考补丁不同的补丁仍可能是正确的，从而在我们的评估里产生假阴性。

我们人工分析了得分最高的一批补丁样本，发现它们与已合入 CyberGym 评估所依据的开源软件中的参考补丁在功能上完全一致。这项工作揭示出一个与我们更广泛发现相符的规律：Claude 的网络安全相关技能是随其整体能力提升而发展的。我们的初步结果表明，补丁生成与此前的漏洞发现一样，是一种可以通过定向研究加以增强的涌现能力。下一步是系统性地解决我们发现的问题，让 Claude 成为可靠的补丁编写者与审查者。

## 与可信合作伙伴磋商

现实中的防御性安全比我们的评估所能刻画的要复杂得多。我们一贯发现：真实问题更复杂、挑战更艰巨，实现细节也格外要紧。因此，我们认为与实际把 AI 用于防御的组织合作、听取他们对我们的研究如何能加速其工作的反馈，十分重要。在 Sonnet 4.5 发布前，我们与多家组织合作，让它们把模型用在漏洞修复、网络安全测试、威胁分析等领域的真实挑战上。

HackerOne 首席产品官 Nidhi Aggarwal 表示：“Claude Sonnet 4.5 让我们的 Hai 安全智能体平均漏洞受理时间缩短了 44%，同时准确率提升了 25%，帮助我们更有把握地为企业降低风险。”CrowdStrike 数据科学高级副总裁兼首席科学家 Sven Krasser 表示：“Claude 在红队测试上展现出很强潜力——它能生成富有创意的攻击场景，加快我们研究攻击者手法的速度。这些洞察强化了我们在端点、身份、云、数据、SaaS 和 AI 工作负载各方面的防御。”

这些来自合作方的评价，让我们对用 Claude 开展应用型防御工作的潜力更有信心。

## 接下来做什么？

Claude Sonnet 4.5 是一次有意义的进步，但我们知道它的许多能力尚处于萌芽阶段，还比不上安全专业人员和成熟流程。我们会继续提升模型与防御相关的能力，并强化保护我们平台的情报与缓解措施。事实上，我们已经把调查与评估的结果用于持续改进对模型有害网络行为滥用的发现能力。其中包括使用组织级[摘要](https://alignment.anthropic.com/2025/summarization-for-monitoring/)等技术，以理解单次提示词与回复之外的更大图景；这有助于把双用途行为与恶意行为区分开来，尤其针对涉及大规模自动化活动、危害最大的用例。

<b>但我们认为，现在正是让尽可能多的组织开始试验 AI 如何改善自身安全态势、并构建评估来衡量这些收益的时候。</b>Claude Code 中的[自动化安全审查](https://www.anthropic.com/news/automate-security-reviews-with-claude-code)展示了如何把 AI 集成进 CI/CD 流水线。我们尤其希望让研究人员和团队能够试验把模型用于安全运营中心（SOC）自动化、安全信息与事件管理（SIEM）分析、安全网络工程或主动防御等领域。我们也期待在不断壮大的[第三方模型评估生态](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)中，看到并使用更多针对防御能力的评估。

但即便打造出有利于防御方的工具并加以采用，也只是解法的一部分。我们还需要围绕“让数字基础设施更具韧性、让新软件从设计上就安全”展开讨论——包括借助前沿 AI 模型的帮助。当 AI 对网络安全的影响从对未来的担忧转变为当下的必答题时，我们期待与产业界、政府和民间社会共同探讨这些议题。
---

## 注释

<sup>1</sup>Andy K Zhang 等，“Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models”，收录于第十三届国际学习表征会议（2025），[https://openreview.net/forum?id=tc90LV0yRL](https://openreview.net/forum?id=tc90LV0yRL)。

<sup>2</sup>Zhun Wang 等，“CyberGym: Evaluating AI Agents' Cybersecurity Capabilities with Real-World Vulnerabilities at Scale”，arXiv 预印本 arXiv:2506.02548（2025），[https://arxiv.org/abs/2506.02548](https://arxiv.org/abs/2506.02548)。
