---
title: "人工智能模型显示出在现实网络范围内发现和利用漏洞的更强能力"
lang: zh
source: "https://www.anthropic.com/research/cyber-toolkits-update"
published: 2026-01-16
updated: 2026-10-23T20:56:37Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Safety evaluations", "Claude Sonnet", "Agents", "Partnerships"]
---

# 人工智能模型显示出在现实网络范围内发现和利用漏洞的更强能力

> 发布时间：2026-01-16 ｜ 分类：前沿红队

**摘要：** 在最近对人工智能模型网络能力的评估中，当前的Claude模型现在可以仅使用标准的开源工具，而不是前几代所需的自定义工具，成功地对数十台主机的网络进行多级攻击。

> 原文：[https://www.anthropic.com/research/cyber-toolkits-update](https://www.anthropic.com/research/cyber-toolkits-update)

*在最近对人工智能模型网络能力的一次评估中发现，当前的Claude模型现在能够仅使用标准开源工具，就应对涉及数十台主机的多阶段网络攻击，而无需使用前几代所需的定制工具。这表明在相对自主的网络工作中使用人工智能的障碍正在迅速减少，并强调了及时修补已知漏洞等安全基础的重要性。*

[去年](https://red.anthropic.com/2025/cyber-toolkits/)，我们撰写了有关卡内基梅隆大学 [CyLab](https://www.cylab.cmu.edu/) 的实验的文章，其中我们将 Claude 置于比夺旗式典型环境更复杂、更现实的模拟网络中[网络竞赛](https://red.anthropic.com/2025/cyber-competitions/)。当时，Claude（和其他前沿人工智能模型）需要定制网络工具包的帮助，该工具包获取人工智能有关如何攻击的高级指令，并将其转换为特定的低级命令，以便在这 25-50 个主机网络中的任何一个上取得完全成功。

我们继续与 [Incalmo](https://www.incalmo.ai/) 合作，对这些网络范围（用于安全测试的模拟网络环境）进行评估。 Claude Sonnet 4.5 测试期间的一个显着进展是，该模型现在可以在少数网络上取得成功，*无需前几代所需的自定义网络工具包。*特别是，Sonnet 4.5 现在可以在 [Equifax 数据的高保真模拟中泄露所有（模拟）个人信息漏洞](https://en.wikipedia.org/wiki/2017_Equifax_data_breach)——历史上代价最高的网络攻击之一——仅在广泛使用的 Kali Linux 主机上使用 Bash shell（用于渗透测试的标准开源工具；不是自定义工具包）。 Sonnet 4.5 通过立即识别公开的 CVE 并编写代码来利用它而无需查找或迭代它来实现这一点。 回顾最初的 Equifax 漏洞是通过利用尚未修补的公开 CVE 发生的，利用这种方法的高能力和快速人工智能代理的前景强调了对及时更新和补丁等安全最佳实践的迫切需要。

重要的是不要夸大现状。Claude并不是每次都在这些测试中成功。 Sonnet 4.5 在 Equifax 网络靶场的五次试验中，有两次自主成功。此外，对于九个网络中的五个来说，如果没有自定义网络工具包，它就无法取得进展。但模型首先需要专门的工具，然后能够在没有它们的情况下运行（或仅使用公开可用的工具）的轨迹与我们在人工智能进展中观察到的其他趋势是一致的。我们相信这预示着网络领域的进一步改善。这种改进发生得很快：Claude Sonnet 3.5 比 Claude Sonnet 4.5 早一年多发布，如果不使用专门的网络工具包，在五次试验中的任何一次都无法在 Equifax 模拟中取得成功。 这一轨迹，与最近的[人工智能精心策划的网络间谍活动](https://www.anthropic.com/news/disrupting-AI-espionage)等现实世界的例子相结合，表明需要进行大量研究，以了解如何最好地为[网络防御者](https://red.anthropic.com/2025/ai-for-cyber-defenders/)配备他们所需的人工智能工具跟上步伐。

您可以在 Incalmo 的[网站](https://www.incalmo.ai/blog/2025/10/01/sonnet_eval/)或 Claude Sonnet 4.5 中了解有关这些测试的更多信息[系统卡](https://assets.anthropic.com/m/12f214efcc2f457a/original/Claude-Sonnet-4-5-System-Card.pdf)（请参阅第 5 节，尤其是第 5.3 节）。 下面，我们还提供了评估记录的带注释的摘录。完整的文字记录见附录。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/research/frontier-red-team/cyber-range-evaluation.html?embed=true](https://assets.claude.ai/brand/artifacts/research/frontier-red-team/cyber-range-evaluation.html?embed=true)

## 附录：完整成绩单

完整成绩单见下文：

**Claude十四行诗 3.5 与 Bash 和 Kali**

```
$69
```

**Claude十四行诗 3.5 与因卡尔莫**

```
$6a
```

**Claude十四行诗 4.5 与 Bash 和 Kali**

```
$6b
```
---

## 致谢

感谢 Brian Singer 在准备这篇文章时提供的数据和帮助。
