---
title: "用于科学计算的长时运行 Claude"
lang: zh
source: "https://www.anthropic.com/research/long-running-claude"
published: 2026-03-23
updated: 2026-10-09T17:03:29Z
categories: ["science"]
tags: ["Claude Code", "Agents", "Discovery", "Context engineering", "Coding", "Claude Opus"]
---

# 用于科学计算的长时运行 Claude

> 发布时间：2026-03-23 ｜ 分类：科学

**摘要：** 一份实用指南，讲如何让 Claude Code 跑数天跨度的科学任务——测试预言机、持久记忆与编排模式。

> 原文：[https://www.anthropic.com/research/long-running-claude](https://www.anthropic.com/research/long-running-claude)

<i>本文中，Discovery 团队的研究者 Siddharth Mishra-Sharma</i>，<i>讲解如何把多日跨度的智能体式编程工作流——测试预言机、持久记忆与编排模式——应用到科学计算任务上，即便那不在自己的专业领域之内。</i>

## 前提

目前多数使用 AI 智能体的科学家工作在会话式循环里，把流程的每一步都攥得很紧。随着模型在过去一年左右[在长周期任务上显著变强](https://metr.org/time-horizons/)，一种新的工作方式浮现出来：与其介入每个细节，不如说清高层目标，放一队智能体自主去干。这让原本要花几天、几周甚至几个月的项目，可能在几小时内完成。某些类型的科学任务很契合这一模式，例如：重新实现一个数值求解器、把用旧 Fortran 方言写的遗留科学软件转换到现代语言、以及对照参考实现调试一个大型代码库。这类任务的共同点是工作边界清晰、成功判据明确，人工监督可以是偶尔的而非连续的。

Anthropic 的 [C 编译器项目](https://www.anthropic.com/engineering/building-c-compiler)展示了这一模式的一个版本：Claude 跨约 2,000 次会话，构建出一个能编译 Linux 内核的 C 编译器。本文讲的是如何为科学计算任务、以一个典型学术实验室为设想，用 Claude Code 搭起类似模式。作为具体例子，我会走一遍用 Claude Opus 4.6 [实现一个宇宙学 Boltzmann 求解器的可微版本](https://github.com/smsharma/clax)。这是一段数值代码，预测大爆炸余辉——宇宙微波背景（CMB）——的统计性质，做法是在早期宇宙中演化光子、重子、中微子与暗物质的耦合方程。

像 [CLASS](http://class-code.net/) 和 [CAMB](https://camb.info/) 这样的 Boltzmann 求解器，是宇宙学科学基础设施的核心部件，让我们能用 <i>Planck </i>和<i> Simons Observatory</i> 等巡天数据来约束宇宙学模型。可微版本——能让梯度传过整个求解器——使基于梯度的推断方法成为可能，大幅加快参数估计。用 JAX 来写在这里很自然，因为它几乎免费地给出自动微分与对加速器（如 GPU）的兼容性。

值得注意的是，这项任务并不在我的核心科学领域内——我对这些工具和这门科学有高层面的熟悉，却没有在合理时间内独自完成它的专长。<i>确实</i>具备该专长的团队，已在 JAX 中构建出带有 CLASS 部分特性的[可微](https://arxiv.org/abs/2311.03291)[求解器](https://arxiv.org/abs/2602.15104)，这些努力通常代表着数月到数年的研究者时间。此处的看点是：一位非领域专家只需极少操控，智能体能否走得更远。

这类任务在结构上不同于 C 编译器项目——后者可以分包给大量并行智能体。相比之下，Boltzmann 求解器是一条深度耦合的流水线：在建模早期宇宙复合过程时，一个小小的数值误差或糟糕近似，都会微妙地把下游一切带偏。因此它需要另一套智能体技能。调试要顺着整条链做因果追溯、并借助领域知识，这可能更适合由单个智能体顺序工作、按需派生子智能体、并用参考实现对分歧做二分定位。

我们会用一台运行 SLURM 作业调度器的 HPC 集群作为计算环境，但核心思路——进度文件、测试预言机、一份规则明确的智能体提示——无论你在哪里跑 Claude Code 都适用。

## 起草计划并在本地迭代

在向「管理一支自主智能体研究团队」转变时，你应把大部分时间（与 Claude 商量着）用来打磨一套指令，清楚写明项目的交付物与相关背景。这些指令应放在根目录的 CLAUDE.md 文件里。Claude 会特别对待这个文件，把它保留在上下文中、并据其把握整体计划。关键在于，Claude 可以一边工作一边编辑这些指令，在解决问题的过程中为后续工作更新它们。

[这里](https://github.com/smsharma/clax/blob/6a6b2330cf25edded1bb31ec57a0091aa794a5d3/CLAUDE.md)是宇宙学 Boltzmann 求解器项目早期的一份 CLAUDE.md，展示在初次尝试编写求解器之后定下的整体计划与设计决策。为得出它，我指定了项目的高层目标——在完全可微的同时与参考 CLASS 实现做到完整功能对齐，并在主要科学产出上设定相对 CLASS 0.1% 的精度目标——再与 Claude 迭代，直到计划看起来令人满意。鉴于 0.1% 是两大权威 Boltzmann 代码 CLASS 与 CAMB 之间的典型一致程度，这似乎是个合适的科学目标。

## 跨会话的记忆

进度文件（此处按惯例称为 CHANGELOG.md）是智能体可携带的长期记忆，起某种实验笔记的作用。在 CLAUDE.md 里，Claude 被要求把进展记录在这个文件中。

一份好的进度文件可以跟踪当前状态、已完成任务、失败过的做法及其失败原因、关键检查点上的精度表，以及已知局限。失败过的做法很重要——没有它们，后续会话会重新去撞同样的死胡同。一条记录可能长这样：「尝试用 Tsit5 解扰动 ODE，系统太刚性，改用 Kvaerno5。」[这里](https://github.com/smsharma/clax/blob/main/CHANGELOG.md)是运行示例的变更日志，展示了这些要素。

## 测试预言机

虽然通过智能体做更开放的科学发现无疑已在不远处，但如今长时运行的自主科学工作，关键取决于智能体有办法知道自己是否正在取得进展。对科学代码而言，这可以是参考实现、可清晰量化的目标，或一套现成的测试套件。指示智能体边做边扩充测试套件并运行测试、以防回归，也很有帮助。在我的示例任务里，Claude 被要求用 [CLASS 的 C 源码](https://github.com/lesgourg/class_public)作为参考实现，构建并持续运行单元测试。

## 用 Git 做协调

Git 可以成为以「放手」方式监控与协调智能体进展的好办法。智能体应在每完成一个有意义的单元工作后提交并推送。这让你在出岔子时有一份可恢复的历史、让进展在本地可见，也能防止比如计算配额在会话中途耗尽时工作丢失。

落到实处，可以是 CLAUDE.md 里的一组指令，例如「每完成一个有意义的单元工作后就提交并推送。每次提交前运行 `pytest tests/ -x -q`。绝不提交会破坏既有通过测试的代码。」

要操控智能体，你随时可以 SSH 进集群、手动重新提示和／或更新它的指令。通常更符合人体工学的做法，是干脆让本地一个 Claude Code 实例替你 SSH 进去跑命令；下文所述的一切也同样适用。

## 执行循环

如上所述，先在本地迭代计划、直到得到一份看起来合理并编码进 CLAUDE.md 的计划，往往很有用。此后，在计算节点上的终端复用器（如 tmux）里启动一个 Claude Code 会话，告诉智能体去哪儿找代码库，然后让它自己炖着。由于会话跑在 tmux 里，你可以脱离、合上笔记本，偶尔查看进展（在 Boltzmann 求解器这一例中，我会在手机上刷 GitHub 看，比如排队买咖啡时）。

在 HPC 集群上，你可能会通过 SLURM 调度器申请一个节点；一份在 tmux 会话中启动 Claude Code 的示例作业脚本可能长下面这样：

```
#!/bin/bash
#SBATCH --job-name=claude-agent
#SBATCH --partition=GPU-shared
#SBATCH --gres=gpu:h100-32:1
#SBATCH --time=48:00:00
#SBATCH --output=agent_%j.log
cd $PROJECT/my-solver
source .venv/bin/activate
export TERM=xterm-256color
tmux new-session -d -s claude "claude; exec bash"
tmux wait-for claude
```

作业启动后，你挂上 tmux 会话，给 Claude Code 下达方向（例如「读 CHANGELOG.md，接上下一个任务」），确认它走在正轨上后脱离。你随时可以重新挂上来查看、操控，或用类似下面的命令开始一项新任务：

```
srun --jobid=JOBID --overlap --pty tmux attach -t claude
```

<b>Ralph 循环：</b>随着模型变强，它们对提示工程、RAG 或上下文塞满这类定制编排的需求会减少。不过在任一给定时点，提供某种程度的脚手架作为能力抬升仍可能有用。例如，当前模型可能受<i>智能体惰性</i>之苦——被要求完成一项复杂的多部分任务时，它们有时会找个借口在整件事做完之前停下（「天晚了，明天再接着弄？」）。

为绕过这一点，一个有用的编排模式是<i>[Ralph 循环](https://ghuntley.com/loop/)</i>，它本质上是一个 <i>for</i> 循环：在智能体宣称完成时把它踢回上下文，问它<i>真的</i>做完了吗。这对长时任务很有用，因为智能体会承认任务不达规格，并继续干到达标为止。其他类似模式包括 [GSD](https://github.com/gsd-build/get-shit-done)（以及[领域专属](https://arxiv.org/abs/2603.20179)的[变体](https://github.com/psi-oss/get-physics-done)），还有 Claude Code 原生的 /loop 命令。

Ralph 可通过 /plugin 安装。Claude Code 里一次典型的调用提示可能长这样

```
/ralph-loop:ralph-loop “Please keep working on the task until the success criterion of 0.1% accuracy across the entire parameter range is achieved.” --max-iterations 20 --completion-promise “DONE”
```

在这里，Claude 会最多迭代 20 次，直到用一句「DONE」咒语保证任务完成。

## 结果

Claude 在[这个项目](https://github.com/smsharma/clax)上从零干了几天，在其各类输出上都与参考 CLASS 实现达到亚百分位的一致。我请 Claude 在项目进程中重构代码若干主要输出——各类 CMB 角功率谱——的精度，同时标出开发中的里程碑。它产出了下面这张图，展示通往亚百分位精度的路径。

![智能体在代码库上工作期间，精度随时间走向亚百分位的路径。](../../media/892007b0679f.webp)

<em>智能体在代码库上工作期间，精度随时间走向亚百分位的路径。</em>

智能体的开发轨迹有些笨拙。例如测试覆盖存在明显缺口——有一阵子它只在单一（基准）参数点上测试代码，大幅缩小了能抓到 bug 的面积。它也会犯低级错误，比如被规范约定绊倒，或花几小时追一个宇宙学家一眼就能看出的 bug；但它始终朝既定的亚百分位精度目标持续推进。

项目的一个副作用是，我通过看 git 提交历史，对 Boltzmann 求解器及其所建模的物理学到了惊人的多东西。这个项目并非出自我的核心科学领域，但跟着 Claude 的渐进进展、并把不认识的查一查，结果成了一种很有效的「渗透式」学科学方式。那份[提交日志](https://github.com/smsharma/clax/commits/main/)读起来像一位速度快、又极度照字面理解的博士后写的实验笔记。

虽然最终的求解器不是生产级的（例如它并非在每个区间都与参考 CLASS 实现达到可接受的精度），但它表明智能体驱动的开发能把数月乃至数年的研究者工作压缩进几天。

这种压缩改变了什么算「空闲时间」。AI 研究里一个普遍体验是：晚上发出一个实验（比如一次训练），第二天早上有看到结果的满足感；不跑实验是有机会成本的。而如今，不跑智能体似乎同样有代价。如果你有算力，也有成功判据明确的项目，那么每一个<i>没有</i>让智能体替你干活的夜晚，都是把潜在进展留在了桌上。
---

## 致谢

我们感谢 Eric Kauderer-Abrams 做同行审阅，也感谢 Xander Balwit、Ethan Dyer、Rebecca Hiscott 提供有益反馈。
