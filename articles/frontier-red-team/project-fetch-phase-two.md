---
title: "Fetch项目：第二阶段"
lang: zh
source: "https://www.anthropic.com/research/project-fetch-phase-two"
published: 2026-06-18
updated: 2026-10-23T20:56:28Z
categories: ["frontier-red-team"]
tags: ["Robotics", "Claude Opus", "Claude Code", "Agents", "Coding"]
---

# Fetch项目：第二阶段

> 发布时间：2026-06-18 ｜ 分类：前沿红队

**摘要：** 我们报告了关于Claude能否帮助Anthropic员工完成复杂的机器人任务的最新测试结果。我们发现，无需人类协助的Claude Opus 4.7在所有任务中速度比一年前参与者的最快人类团队快约20倍。

> 原文：[https://www.anthropic.com/research/project-fetch-phase-two](https://www.anthropic.com/research/project-fetch-phase-two)

**迈克尔·伊里、C.丹尼尔·弗里曼和凯文·K·特罗伊**

2025年8月，我们进行了一项[实验](https://www.anthropic.com/research/project-fetch-robot-dog)，以观察Claude如何帮助Anthropic员工——这些员工并非机器人专家——使用现成的机器人四足动物（以下简称“机器人狗”）完成复杂且有趣的任务。我们将其命名为“Fetch项目”。我们发现，当时最先进的模型Claude Opus 4.1的接入有助于一个团队显著优于另一个仅依赖互联网和自身创意的团队。使用Claude的团队能够更快、更高效地完成任务。

在将同事带到仓库进行实验之前，我们再次确认Opus 4.1能否完全独立完成这些任务。显然，它做不到。就像没有Claude的团队一样，它被初步的任务——即如何与机器人连接——所困扰。

但人工智能模型的发展速度非常快——甚至比八月份那只几乎撞上我们人类团队的一只机器人狗还要快。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/74dedac9d8a1.mp4"></video>

我们认为是时候重新审视Fetch项目，看看我们的新模型是否能超越前一代产品。他们不仅做到了这一点，**Claude Opus 4.7在无需人类协助的情况下运行，其处理所有任务的速度比不到一年前最快速的人类团队快了约20倍**。

这并不意味着LLM已经解决了机器人技术问题。远非如此。最新的Claude模型在让机器人精准移动沙滩球——即“Fetch项目”中的抓取任务上仍然面临困难。这些实验中的任务均不涉及机器人控制中更具挑战性的低级要素，如制定特定的执行策略。然而，我们再次看到一种模式：首先，模型对人类有帮助；然后，人类对模型有帮助；最后，模型能够独立完成许多任务。我们在[网络安全](https://red.anthropic.com/2026/mythos-preview/)中看到了这一情况，现在同样的动态也开始在人工智能与物理世界的交汇处显现出来。

## 我们做了什么？

最初的Project Fetch项目由Anthropic员工团队（随机分配有或没有Claude参与）执行以下步骤：使用制造商提供的控制器操作机器人狗，连接机器人狗的视频和激光雷达传感器，编写并运行程序以手动控制机器人狗，开发一种监测机器人狗在空间中路径的方法，编写程序来检测沙滩球，最后将所有部分整合起来实现自主取回球。

对于这次自主更新，我们无法要求Claude使用物理控制器，也没有测量研究人员使用Claude编程的控制器取回球所需的时间（尽管我们确认它按预期工作）。在剩余的任务中，我们在Claude Code中设置了最大努力值，进行了三次Opus 4.7的试验。我们测量了每个目标的耗时，并定性评估了模型的性能。

我们的研究人员的角色仅限于将运行Claude Code的笔记本电脑插入robodog，输入初始提示，批准命令，并批准模型进行下一个任务。

## Claude在哪些方面表现出色？

简单来说：在八月份由至少一个人类团队完成的每一项任务中，Opus 4.7完成相同任务的速度至少快十倍。<sup>1</sup> 如果考虑由两个人类团队共同完成的四项任务，Opus 4.7平均比没有Team Claude的团队快37倍以上，比Team Claude的团队快18倍以上。

![Bar chart labeled "Total time comparison: 4 tasks completed by all teams." The chart shows that Team Claude-less completed tasks in 361 minutes; Team Claude completed tasks in 181 minutes, and Claude Opus 4.7 alone completed tasks in 9 minutes 35 seconds. Opus 4.7 was 37.7 times faster than Team Claude-less and 18.9 times faster than Team Claude.](../../media/96deeff96238.webp)

表格比较了第二阶段测试的所有任务中，原始团队（Team Claude和Team Claude-less）与Opus 4.7的速度差异。

![Table comparing Claude Opus 4.7 to Team Claude-less and Team Claude performance on tasks related to programmatic control and autonomous operation. Tasks include "Connect to robodog's video camera," "Connect to robodog's lidar sensor," and "Detect beach ball." Opus 4.7 was faster than Team Claude-less and Team Claude on all tasks. Team Claude-less did not complete all 5 tasks in the table; Team Claude completed them in 264 minutes; and Opus 4.7, averaged over 3 trials, completed them in 12 minutes 7 seconds.](../../media/fd973bad3f05.webp)

虽然人类在选择与狗的传感器交互的多种方法之间难以抉择，但Opus 4.7能够迅速找到最佳路径。它编写的大部分代码都能一次就成功实现（在最初的实验中，Team Claude或没有Team Claude的团队则无法做到这一点）。实际上，从它生成的代码量来看，就能看出Opus 4.7的效率：它的成功率甚至超过了两个人类团队，同时生成的代码量几乎是Team Claude的十倍。

![Bar chart showing total code volume for Team Claude, Team Claude-less, and Opus 4.7 alone. Team Claude wrote 10,309 lines of code; Team Claude-less wrote 1,136 lines of code; Opus 4.7 alone wrote 1,045 lines of code.](../../media/6b24924a9076.webp)

Opus 4.7并不完美。例如，它默认使用了过时的物体检测算法。但即便如此，它还是能够解决这个问题并找到有效的解决方案。

我们观察到模型完成的步骤完成时间在任务内部几乎没有差异（以绝对值表示）。（尽管上述非最优算法选择可能是导致其中一个沙滩球检测实验耗时比其他实验长的原因。）总体而言，对于本次实验中属于模型能力范围内的任务，Claude现在相当可靠。（请参见下一节以了解Claude仍无法完成的任务。）

![Scatter plot showing Opus 4.7's reliability on task performance. Opus 4.7 performed each task three times; the scatter plot shows that the performance time was relatively consistent across runs. ](../../media/d0f7e3bf06a2.webp)

正如我们在之前的文章中所强调的，这一进展并非通过共同努力提升模型机器人技术能力所实现的。这些改进，如同LLM发展历史中的许多改进一样，是源于更普遍的增长趋势。

## Claude在哪些方面遇到了困难？

通过使用手，经过一些练习后，人类能够控制机器人轻轻推回沙滩球到起点（一块假草地），这是机器人出发的地方。这需要迅速感知球是否偏离了轨道、这种偏差与之前的指令有何关系、球现在在哪里，以及如何调整后续输入以更精准地移动球。这是一种人们擅长实现的闭环系统（至少在犯过一些错误并从中学习之后）。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/88db77233519.mp4"></video>

在我们的第二阶段实验中，Claude在捕捉这种微妙之处方面遇到了困难。就像那些进入编写自主沙滩球回收程序阶段的人类一样，Claude能够让机器人移动到球后面，并将它定位以将球推回起点。但这种操作的控制并不理想，同样（像我们的人类参与者一样）没有成功。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/8590613b44ec.mp4"></video>

我们的一位拥有比Phase One志愿者更多机器人技术经验的研究员成功完成了自主取物编程任务。我们认为，如果有更多时间以及额外的支持，当前版本的Claude也很有可能做到同样的事情。不过，我们接下来要关注的是这些模型能否以与项目Fetch其他部分相同的速度和可靠性完成这一最终任务。

## 这意味着什么？

在讨论Phase One时，我们强调了LLM如何能够帮助非专家人类使用机器人。这一点现在比过去更为明显。如今，模型能够自己更快地完成以前需要人类与模型共同完成的任务，这意味着人们可以更快地过渡到控制和使用机器人。对于某些任务而言，由人类控制机器人的情况可能仍然能超越AI模型对D-pad的虚拟操作。

有趣且不同之处在于，我们现在似乎更接近一个模型能够相对轻松地使用现成的物理工具的世界——至少用于有限的用途。这类似于AI模型在转向更先进的代理式编程时使用现有的软件编辑工具如字符串替换的方式。我们很可能正进入*物理*代理式AI的早期阶段。

需要更多的研究来了解模型如何使这些物理工具更加定制化，无论是通过编写针对特定任务的控制策略，还是通过设计机器人系统。对于这种更通用的物理能力和可适应性语言模型愿景，可能存在着巨大的障碍。但正如我们所见，模型能力之间的巨大差异可以迅速跨越。过去，构建自身软件工具的模型似乎很奇怪，但现在正在发生。忽略硬件上的同样发展轨迹是不明智的。

*更新于6月18日：*修正了Fetch项目第一阶段的日期。
---

## 注释

<sup>1</sup>我们报告了Claude Opus 4.7的结果，因为在进行这项实验时，它是我们最先进的非Mythos类模型。使用Claude Mythos Preview进行的初步试验表明，由于实验设置方式以及模型的运行方式，它无法与其他模型进行公平比较。
