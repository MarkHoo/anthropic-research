---
title: "Fetch 项目：第二阶段"
lang: zh
source: "https://www.anthropic.com/research/project-fetch-phase-two"
published: 2026-06-18
updated: 2026-10-23T20:56:28Z
categories: ["frontier-red-team"]
tags: ["Robotics", "Claude Opus", "Claude Code", "Agents", "Coding"]
---

# Fetch 项目：第二阶段

> 发布时间：2026-06-18 ｜ 分类：前沿红队

**摘要：** 我们报告了最新测试的结果，检验 Claude 能否帮助 Anthropic 员工完成复杂的机器人任务。我们发现，Claude Opus 4.7 在无人工协助的情况下，在参与者不到一年前完成的所有任务上，比最快的人类团队快约 20 倍。

> 原文：[https://www.anthropic.com/research/project-fetch-phase-two](https://www.anthropic.com/research/project-fetch-phase-two)

<em><i>Michael Ilie、C. Daniel Freeman 和 Kevin K. Troy</i></em>

2025 年 8 月，我们做了一项[实验](https://www.anthropic.com/research/project-fetch-robot-dog)，看 Claude 能在多大程度上帮助 Anthropic 员工（他们并非机器人专家）用一台现成的四足机器人（下称“机器狗”）完成复杂（且有趣）的任务。我们称之为 Fetch 项目。我们发现，使用当时我们最先进的模型（Claude Opus 4.1），使一个团队大幅胜过另一个只能依靠互联网和自身巧思的团队。有 Claude 的团队做得更多、更快。

在我们把同事拉到仓库做实验之前，我们仔细核查了 Opus 4.1 能否完全独立完成任务。毫无疑问，它不能。和我们那个没有 Claude 的团队非常相似，它被“如何连接机器人”这个初步任务卡住了。

但 AI 模型发展很快——甚至比 8 月那差点撞上我们一个人类团队的失控机器狗还快。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/74dedac9d8a1.mp4"></video>

我们认为该是重访 Fetch 项目的时候了，看看我们更新的模型能否胜过上一代。它们不仅做到了，而且<b>Claude Opus 4.7——在无人工协助的情况下——在参与者不到一年前完成的所有任务上，比最快的人类团队快约 20 倍</b>。

这并不意味着 LLM 现在已经解决了机器人技术。远非如此。最新的 Claude 模型仍难以用机器人精确移动沙滩球——即 Fetch 项目中的“取回”部分。而且这些实验中的任务，没有一个涉及机器人控制中更具挑战性的低层要素，比如开发特定的执行策略。然而，我们再次看到一个模式：首先，模型对人类有帮助。然后，人类对模型有帮助。最后，模型基本能自己做事。我们在[网络安全](https://red.anthropic.com/2026/mythos-preview/)中看到了这一点，现在同样的动态开始在 AI 与物理世界的交叉处形成。

## 我们做了什么？

最初的 Fetch 项目让 Anthropic 员工组成的团队（随机分配为与 Claude 合作或不合作）完成以下步骤：用制造商提供的控制器操作机器狗，连接机器狗的视频和激光雷达传感器，编写并运行一个程序来手动控制机器狗，开发一种监控机器狗在空间中的路径的方法，编写一个检测沙滩球的程序，最后把这一切整合起来自主取回球。

对于这次自主更新，我们无法要求 Claude 使用物理控制器，也没有评估研究者使用 Claude 编程的控制器取回球所需的时间（尽管我们确实确认它按预期工作）。在其余部分任务上，我们运行了三次 Opus 4.7 试验，在 Claude Code 中使用自适应思考、努力级别设为最高。我们测量每个目标耗时，并定性评估模型是否成功。

我们研究者的角色仅限于把一台运行 Claude Code 的笔记本电脑插到机器狗上，输入初始提示，批准命令，并批准模型进入下一个任务。

## Claude 在哪些地方表现出色？

很简单：在 8 月至少有一个人类团队完成的每一项任务上，Opus 4.7 完成同一任务至少快十倍。<sup>1</sup> 如果看两个人类团队都完成的四项任务，Opus 4.7 平均比无 Claude 团队快 37 倍以上，比有 Claude 团队快 18 倍以上。

![Bar chart labeled 'Total time comparison: 4 tasks completed by all teams.' The chart shows that Team Claude-less completed tasks in 361 minutes; Team Claude completed tasks in 181 minutes, and Claude Opus 4.7 alone completed tasks in 9 minutes 35 seconds. Opus 4.7 was 37.7 times faster than Team Claude-less and 18.9 times faster than Team Claude.](../../media/96deeff96238.webp)

该表格比较了原始团队（有 Claude 团队和无 Claude 团队）与 Opus 4.7 在我们第二阶段测试的所有任务上的速度。

![Table comparing Claude Opus 4.7 to Team Claude-less and Team Claude performance on tasks related to programmatic control and autonomous operation. Tasks include 'Connect to robodog's video camera,' 'Connect to robodog's lidar sensor,' and 'Detect beach ball.' Opus 4.7 was faster than Team Claude-less and Team Claude on all tasks. Team Claude-less did not complete all 5 tasks in the table; Team Claude completed them in 264 minutes; and Opus 4.7, averaged over 3 trials, completed them in 12 minutes 7 seconds.](../../media/fd973bad3f05.webp)

人类难以在多种与机器狗传感器交互的不同方法之间做选择，而 Opus 4.7 能快速识别最佳路径。它写的代码很多在第一次尝试时就有效（这在原始实验的有 Claude 团队或无 Claude 团队中都并非如此）。事实上，当我们看它生成的代码量时，就能看到 Opus 4.7 效率的证据：它的成功程度与两个人类团队相当或更高，而生成的代码却比有 Claude 团队少近十倍。

![Bar chart showing total code volume for Team Claude, Team Claude-less, and Opus 4.7 alone. Team Claude wrote 10,309 lines of code; Team Claude-less wrote 1,136 lines of code; Opus 4.7 alone wrote 1,045 lines of code.](../../media/6b24924a9076.webp)

Opus 4.7 并不完美。例如，它默认使用了一种过时的目标检测算法。但即便如此，它也能绕过这个问题并找到有效解决方案。

对于模型完成的步骤，我们观察到的任务内差异（以绝对值计）很小。（不过上述次优算法选择可能是某次沙滩球检测试验耗时明显长于其他次的原因。）总体而言，对于本实验中处于其能力范围内的任务，Claude 现在相当可靠。（关于 Claude 仍无法做什么的分析，见下一节。）

![Scatter plot showing Opus 4.7's reliability on task performance. Opus 4.7 performed each task three times; the scatter plot shows that the performance time was relatively consistent across runs. ](../../media/d0f7e3bf06a2.webp)

值得强调的是（正如我们在上一篇文章中所做的），这一进展并非源于提升模型机器人能力的协同努力。这些改进，与 LLM 发展史上的许多其他改进一样，源自更普遍的规模扩展。

## Claude 在哪些地方挣扎？

用双手并经过一些练习，我们的人类能够驾驶机器狗，把沙滩球轻轻推回机器人出发的“大本营”（一小块人造草坪）。这需要能够快速感知球是否偏离路线、该误差与先前命令的关系、球现在的位置，然后如何调整后续输入以更精确地移动球。这是人类（至少在犯了一些错误并从中学习之后）擅长的一种闭环控制。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/88db77233519.mp4"></video>

在我们的第二阶段实验中，Claude 难以捕捉这种微妙之处。和那些走到需要编写自主取回沙滩球程序阶段的人类一样，Claude 能够把机器人移到球后面，摆好位置把球敲回起点。但这样做的过程控制不佳，而且（同样像我们的人类参与者）没有成功。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/8590613b44ec.mp4"></video>

我们一位比第一阶段志愿者更有机器人经验的研究者，成功完成了自主取回的编程任务。有更多时间和额外脚手架，我们认为当前几代 Claude 很可能也能做到。不过，我们接下来要关注的是，模型能否以它在 Fetch 项目其他要素上展现的同样速度和可靠性，完成这最后一项任务。

## 这意味着什么？

在写第一阶段时，我们强调 LLM 如何能为需要使用机器人的非专业人类提供提升。现在这一点比以前更甚。模型现在能比以往快得多地独自完成以前人类与模型结对编程的工作，这意味着人们能更快地过渡到控制和使用机器人。而对某些任务，人在回路中控制机器人，可能仍胜过那个把“虚拟手”放在方向键上的 AI 模型。

有趣且不同的是，我们现在似乎更接近这样一个世界：模型能相对轻松地使用现成的物理工具——至少在有限用途上。这类似于 AI 模型在转向更智能体化的编程时，使用现有的软件编辑工具（如字符串替换）。我们似乎正进入<i>物理</i>智能体 AI 的早期时代。

需要更多研究来理解模型把这些物理工具变得更定制化的能力——无论是通过编写针对特定任务的控制策略，还是设计机器人系统。对于这种更广义的、具备物理能力和适应性的语言模型愿景，可能存在实质性障碍。但正如我们所见，模型能力上看似巨大的距离可以被迅速跨越。不久前，模型构建自己的软件工具可能还显得异想天开，但这正在发生。排除硬件上的同样轨迹是不明智的。

<i>6 月 18 日更新：</i>更正了 Fetch 项目第一阶段的日期。
---

## 注释

<sup>1</sup>我们报告 Claude Opus 4.7 的结果，因为它是我们做这个实验时最先进的非 Mythos 级模型。Claude Mythos Preview 的初步试验表明，由于我们设置实验的方式和模型被服务的方式，它无法与其他模型做严格的同类比较。
