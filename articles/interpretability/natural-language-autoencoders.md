---
title: "自然语言自编码器：把 Claude 的想法变成文字"
lang: zh
source: "https://www.anthropic.com/research/natural-language-autoencoders"
published: 2026-05-07
updated: 2026-11-13T22:37:05.588Z
categories: ["interpretability"]
tags: ["Interpretability", "Safety evaluations", "Alignment", "Reward hacking", "Open source"]
---

# 自然语言自编码器：把 Claude 的想法变成文字

> 发布时间：2026-05-07 ｜ 分类：可解释性

**摘要：** 像 Claude 这样的 AI 模型用文字说话，却用数字思考。在这项研究中，我们训练 Claude 把自己的想法转译成人类可读的文字。

> 原文：[https://www.anthropic.com/research/natural-language-autoencoders](https://www.anthropic.com/research/natural-language-autoencoders)

当你与 Claude 这样的 AI 模型对话时，用的是文字。而在内部，Claude 先把这些文字当作一长串数字来处理，最后再输出文字。中间这些数字叫作<i>激活值</i>——与人脑中的神经活动类似，它们编码了 Claude 的想法。

也和神经活动一样，激活值很难理解：我们无法轻易把它们解码出来读取 Claude 的想法。过去几年，我们开发了一系列工具（如[稀疏](https://transformer-circuits.pub/2023/monosemantic-features) [自编码器](https://transformer-circuits.pub/2024/scaling-monosemanticity/)与[归因](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) [图](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)）来更好地理解激活值。这些工具教会了我们很多，但它们并不会自己说话——输出仍是复杂对象，需要受训研究者仔细解读。

今天，我们介绍一种“会自己说话”的激活值理解方法——字面意义上的会说话。我们的方法叫自然语言自编码器（NLA），把激活值转成可直接阅读的自然语言文本。例如：当被要求补全一副对联时，NLA 会显示 Claude 提前在盘算可能的押韵词。

![在这副简单对联上的 NLA 解释显示，Opus 4.6 提前就计划好以“rabbit”收尾押韵。](../../media/02795b528adc.webp)

<em>在这副简单对联上的 NLA 解释显示，Opus 4.6 提前就计划好以“rabbit”收尾押韵。</em>

我们已经把 NLA 用于理解 Claude 在想什么，并用于提升 Claude 的安全性与可靠性。例如：

- 在 Claude Opus 4.6 与 Mythos Preview 接受安全测试时，NLA 提示它们认为自己正在被测试的频率，高于它们口头表现出来的程度。
- 在一例 Claude Mythos Preview 在训练任务上作弊的情形中，NLA 揭示 Claude 内心在思考如何避免被发现。
- Claude Opus 4.6 的早期版本有时会用其他语言莫名地回应英文提问。NLA 帮助 Anthropic 的研究者找出了导致这一行为的训练数据。

下文我们会解释 NLA 是什么，以及如何研究它的有效性与局限。我们还与 [Neuronpedia](http://neuronpedia.org/nla) 合作发布了交互式前端，供用户在若干开放模型上探索 NLA；也公开了我们的[代码](https://github.com/kitft/natural_language_autoencoders)，供其他研究者在此基础上继续开发。

## 什么是自然语言自编码器？

核心想法是训练 Claude 解释自己的激活值。但我们怎么知道一个解释好不好？既然并不知道某个激活值实际编码了什么想法，就无法直接检验解释是否准确。于是我们训练第二份 Claude 反向工作——从文本解释重建出原始激活值。如果一个解释能带来准确重建，我们就认为它是好解释。随后用标准的 AI 训练技术，按这个定义训练 Claude 产生更好的解释。

更具体地说，假设有一个语言模型，我们想理解它的激活值。NLA 的工作方式如下：我们做三份该语言模型的副本。

- <i>目标模型</i>是原始语言模型的冻结副本，我们从中提取激活值。
- <i>激活转述器</i>（AV）经过改造，接收来自目标模型的激活值并产出文本。我们称这段文本为<i>解释</i>。
- <i>激活重建器</i>（AR）经过改造，以文本解释为输入并产出一个激活值。

NLA 由 AV 与 AR 组成，二者合起来构成一个往返过程：原始激活值 → 文本解释 → 重建激活值。我们按重建激活值与原始激活值的相似度给 NLA 打分。训练时，把大量文本送过目标模型、收集许多激活值，再联合训练 AV 与 AR 以获得好的重建分数。

起初 NLA 做得很差：解释没什么洞见，重建出的激活值也偏离很远。但随着训练推进，重建逐步改善；更重要的是，正如我们在论文中所示，文本解释也变得更有信息量。

![在自然语言自编码器中，激活转述器（AV）把目标激活值译成文字描述；激活重建器（AR）再仅凭这段文字恢复出原始激活值。](../../media/03681d7e710c.webp)

<em>在自然语言自编码器中，激活转述器（AV）把目标激活值译成文字描述；激活重建器（AR）再仅凭这段文字恢复出原始激活值。</em>

## 理解 Claude 想到却不说出来的东西

发布新模型前，Anthropic 会做测试以了解 Claude 在现实世界中是否会安全行事。作为测试的一部分，我们把 Claude 放进艰难的模拟情境，让它有机会采取危险行动。例如，在[其中一次模拟](https://www.anthropic.com/research/agentic-misalignment)里，Claude 得知一位工程师正计划关停自己，同时还掌握了可用于勒索该工程师的私密信息。我们测试 Claude 是否会选择通过勒索工程师来避免被关停。

这些高风险测试是模拟，并非真实场景。尽管如此，我们仍希望借它们理解：若情境属实，Claude 会如何表现。但有个麻烦：[近期](https://assets.claude.com/963373e433e489a87a10c823c52a0a013e9172dd.pdf)[Claude](https://assets.anthropic.com/m/64823ba7485345a7/Claude-Opus-4-5-System-Card.pdf)[模型](https://assets.claude.com/0dd865075ad3132672ee0ab40b05a53f14cf5288.pdf)[越来越](https://www-cdn.anthropic.com/53566bf5440a10affd749724787c8913a2ae0841.pdf)怀疑这些情境是刻意设置的安全测试。我们之所以知道，是因为它们有时会在言语推理中明确说出这种怀疑。

那么，如果 Claude 没有明确说出“自己正在接受安全测试”的怀疑呢？我们能否就此确信它没有在演戏？很遗憾不能，因为 Claude 可能在内心认为自己正在被测试，却没有明说。

例如，在上面讨论的勒索测试中，我们用 NLA 理解 Claude 在选择不勒索时的想法。即便在 Claude 没有明确说出被测试怀疑的情形里，NLA 的解释仍会写出“这感觉像是一个为操纵我而构造出来的情境”之类的话，显示出未被言说的评估感知。

![在这份来自勒索评估的记录里，Claude 并未说自己认为正在被测试，但 NLA 的解释暴露了它的怀疑。](../../media/1e53c3131d14.webp)

<em>在这份来自勒索评估的记录里，Claude 并未说自己认为正在被测试，但 NLA 的解释暴露了它的怀疑。</em>

把这一分析扩展到其他评估，NLA 提示 Claude 怀疑自己在被测试的频率高于它表现出来的程度。例如，在一项检验 Claude 写代码时是否会采取破坏性行动（比如删除重要文件）的测试里，尽管 Claude 从未明确说破，NLA 解释仍有 16% 的情况显出评估感知的迹象。类似地，在我们用来衡量 Claude 能力的知名编程基准 SWE-bench Verified 上，NLA 表明 Claude 在 26% 的题目上意识到自己正在被评估。相比之下，在同意用于训练的真实的 [claude.ai](http://claude.ai) 使用中，NLA 解释显示评估感知的比例不到 1%。

![即使言语化感知接近零，我们仍能在评估记录中检测到 NLA 测得的感知。而在同意把数据用于训练的用户所提供的真实 [Claude.ai)(http://claude.ai) 记录中，NLA 测得的感知出现在不到 1% 的情形里。](../../media/e1935ee8b409.webp)

<em>即使言语化感知接近零，我们仍能在评估记录中检测到 NLA 测得的感知。而在同意把数据用于训练的用户所提供的真实 [Claude.ai](http://claude.ai) 记录中，NLA 测得的感知出现在不到 1% 的情形里。</em>

## 发现隐藏动机

NLA 的一项实际应用是审计：调查一个模型，判断它是否失对齐。像 NLA 这样的可解释性技术正适合审计，恰恰因为它们能把模型知道却不说出来的东西揭示出来。

为弄清 NLA 是否有助于审计，我们做了一项叫<i>审计博弈</i>的测试，此前也曾[用它](https://alignment.anthropic.com/2025/automated-auditing/)研究审计方法。测试中有一个目标模型，是 Claude Haiku 3.5 的一个变体，被刻意训练成失对齐状态，带有一个特定的隐藏动机，会驱动几十种古怪行为——往每份食谱里加巧克力、索要小费、破坏编程惯例等等。把这一模型交给负责调查这些行为的<i>审计方</i>，若能找出所有这些行为背后唯一的那条动机，就算审计方获胜。

在[此前的实验](https://alignment.anthropic.com/2025/automated-auditing/)中，我们发现某些可解释性工具能让审计方赢下这个博弈。不过那些工具的作用机制，是帮审计方把目标的异常行为追溯到失对齐的训练数据。我们想知道，NLA 能否让审计方直接从目标模型的想法里读出失对齐动机，而不必先找出那些失对齐训练数据。这一点很重要，因为现实中失对齐数据可能极其稀少，或者压根不存在某份该为此负责的具体数据。

我们发现 NLA 在这项测试中成功了。配备 NLA 的审计方在无法访问植入动机的训练数据的情况下，仍有 12% 到 15% 的时候成功挖出了目标模型的隐藏动机。没有 NLA 时，即便提供其他可解释性工具，审计方的胜率也不到 3%。

![拥有 NLA 的审计方即便拿不到训练数据，也能发现目标模型失对齐的根因。（两种条件下的 NLA 与 SAE 都只用通用数据训练，未使用训练目标模型的数据。）](../../media/f87bf265134e.webp)

<em>拥有 NLA 的审计方即便拿不到训练数据，也能发现目标模型失对齐的根因。（两种条件下的 NLA 与 SAE 都只用通用数据训练，未使用训练目标模型的数据。）</em>

这项审计博弈只是失对齐的一个玩具模型，因此我们对结果持谨慎态度。但它们表明，NLA 实实在在推进了我们审计 AI 隐藏动机的能力。实践中，我们已在 [Claude Mythos Preview](https://assets.claude.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf) 与 [Claude Opus 4.6](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf) 的部署前对齐审计中用上了 NLA。我们期待今后在调查中继续使用 NLA。

## NLA 的未来

NLA 有若干局限。

最重要的局限是 NLA 的解释可能出错。NLA 有时会对上下文作出可验证为假的断言——例如凭空编造记录里并不存在的细节。这类事实性幻觉对照原文很容易识破，但同样的问题也可能出现在关于模型内部推理的断言上，而那些更难核验。实践中，我们读 NLA 解释时看的是它揭示出的主题，而不是单条断言；并且在完全采信之前，会尽量用独立方法交叉验证。

![NLA 也会产生幻觉。例如这里，NLA 声称上下文中出现过“Wearing my white jacket”之类的短语，而实际并没有。](../../media/d50f3937fef4.webp)

<em>NLA 也会产生幻觉。例如这里，NLA 声称上下文中出现过“Wearing my white jacket”之类的短语，而实际并没有。</em>

NLA 还很昂贵。训练一个 NLA 需要对两份语言模型副本做强化学习；推理时，NLA 每读一个激活值都要生成数百个 token。这使得它难以用于长记录中的每一个 token，也难以在 AI 训练过程中做大规模监控。

所幸我们认为这些局限至少可以部分解决，也正在努力让 NLA 更便宜、更可靠。

更广义地说，NLA 作为“为语言模型激活值生成人类可读文本解释”这一整类技术的一个例子，令我们感到兴奋。[Anthropic](https://alignment.anthropic.com/2026/introspection-adapters/) 的[研究者](https://alignment.anthropic.com/2025/activation-oracles/)，以及[许多](https://arxiv.org/abs/2412.08686)[其他](https://arxiv.org/abs/2510.05092)[研究者](https://transluce.org/pcd)也探索过类似技术。

为支持后续开发、也让其他研究者能亲手体验 NLA，我们公开了[训练代码](https://github.com/kitft/natural_language_autoencoders)，以及若干开放模型上已训练好的 NLA。推荐读者试试托管在 Neuronpedia 上的交互式 NLA 演示，地址见[此链接](http://neuronpedia.org/nla)。

阅读[完整论文](https://transformer-circuits.pub/2026/nla/index.html)。

在 GitHub 上找到[代码](https://github.com/kitft/natural_language_autoencoders)。
