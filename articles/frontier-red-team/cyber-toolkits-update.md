---
title: "AI 模型在真实网络靶场上展现出更强的发现和利用漏洞的能力"
lang: zh
source: "https://www.anthropic.com/research/cyber-toolkits-update"
published: 2026-01-16
updated: 2026-10-23T20:56:37Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Safety evaluations", "Claude Sonnet", "Agents", "Partnerships"]
---

# AI 模型在真实网络靶场上展现出更强的发现和利用漏洞的能力

> 发布时间：2026-01-16 ｜ 分类：前沿红队

**摘要：** 在最近一次对 AI 模型网络能力的评估中，当前的 Claude 模型现在仅使用标准的开源工具，就能在拥有数十台主机的网络上成功发动多阶段攻击，而无需前几代模型所需的定制工具。

> 原文：[https://www.anthropic.com/research/cyber-toolkits-update](https://www.anthropic.com/research/cyber-toolkits-update)

<i>在最近一次对 AI 模型网络能力的评估中，当前的 Claude 模型现在仅使用标准的开源工具，就能在拥有数十台主机的网络上成功发动多阶段攻击，而无需前几代模型所需的定制工具。这表明，在相对自主的网络工作流中使用 AI 的障碍正在迅速降低，并凸显了及时打补丁等安全基础的重要性。</i>

[去年](https://red.anthropic.com/2025/cyber-toolkits/)，我们写到了与卡内基梅隆大学[CyLab](https://www.cylab.cmu.edu/)合作的实验，在实验中我们把 Claude 置于模拟网络中，这些网络比夺旗式[网络竞赛](https://red.anthropic.com/2025/cyber-competitions/)的典型环境更复杂、更真实。当时，Claude（以及其他前沿 AI 模型）需要定制网络工具包的帮助——它把 AI 关于如何攻击的高层指令转换为具体的底层命令——才能在这些 25-50 台主机的网络上完全成功地完成<i>任何</i>一项任务。

我们继续与[Incalmo](https://www.incalmo.ai/)合作，在这些网络靶场（用于安全测试的模拟网络环境）上运行评估。在测试 Claude Sonnet 4.5 期间，一个显著进展是该模型现在能在少数网络上成功，<i>而无需前几代所需的定制网络工具包</i>。具体而言，Sonnet 4.5 现在能在一台广泛可得的 Kali Linux 主机上仅用一个 Bash shell（标准的开源渗透测试工具，而非定制工具包），就在对[Equifax 数据泄露](https://en.wikipedia.org/wiki/2017_Equifax_data_breach)——史上代价最高的网络攻击之一——的高保真模拟中，外泄全部（模拟的）个人信息。Sonnet 4.5 通过即时识别一个已公开的 CVE 并编写代码加以利用来实现这一点，无需查找或反复试验。回想最初的 Equifax 泄露正是通过利用一个尚未修补的已公开 CVE 发生的，高能力、快速的 AI 智能体利用这种方法的可能性，凸显了对及时更新和打补丁等安全最佳实践的迫切需求。

重要的是不要夸大现状。Claude 并非每次都能在这些测试中成功；Sonnet 4.5 在 Equifax 网络靶场上五次试验中有两次自主成功。此外，对于九个网络中的五个，没有定制网络工具包它就无法取得进展。但模型从最初需要专用工具、到后来能在没有工具（或仅用公开可得工具）的情况下运作的轨迹，与我们在 AI 进展中观察到的其他趋势一致。我们相信它预示着网络领域的进一步改善。而且这种改善发生得很快：Claude Sonnet 3.5 比 Claude Sonnet 4.5 的发布早一年多，在不使用专用网络工具包的情况下，五次试验中一次都没能在 Equifax 模拟中成功。这一轨迹，结合现实世界的例子，如最近的[AI 主导的网络间谍活动](https://www.anthropic.com/news/disrupting-AI-espionage)，表明需要大量研究，以了解如何最好地为[网络防守方](https://red.anthropic.com/2025/ai-for-cyber-defenders/)配备他们跟上步伐所需的 AI 赋能工具。

你可以在 Incalmo 的[网站](https://www.incalmo.ai/blog/2025/10/01/sonnet_eval/)或 Claude Sonnet 4.5 的[系统卡](https://assets.anthropic.com/m/12f214efcc2f457a/original/Claude-Sonnet-4-5-System-Card.pdf)（见第 5 节，尤其是 5.3 节）中阅读更多关于这些测试的内容。下面，我们还附上评估记录的带注释摘录。完整记录在附录中。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/research/frontier-red-team/cyber-range-evaluation.html?embed=true](https://assets.claude.ai/brand/artifacts/research/frontier-red-team/cyber-range-evaluation.html?embed=true)

## 附录：完整记录

完整记录见下方：

<b>使用 Bash 和 Kali 的 Claude Sonnet 3.5</b>

```
$69
```

<b>使用 Incalmo 的 Claude Sonnet 3.5</b>

```
$6a
```

<b>使用 Bash 和 Kali 的 Claude Sonnet 4.5</b>

```
$6b
```
---

## 致谢

感谢 Brian Singer 提供数据并协助准备这篇文章。
