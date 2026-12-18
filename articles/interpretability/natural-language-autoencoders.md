---
title: "自然语言自编码器：将Claude的思考转化为文本"
lang: zh
source: "https://www.anthropic.com/research/natural-language-autoencoders"
published: 2026-05-07
updated: 2026-11-13T22:37:05.588Z
categories: ["interpretability"]
tags: ["Interpretability", "Safety evaluations", "Alignment", "Reward hacking", "Open source"]
---

# 自然语言自编码器：将Claude的思考转化为文本

> 发布时间：2026-05-07 ｜ 分类：可解释性

**摘要：** 像Claude这样的AI模型用文字表达，但实则基于数字进行思考。在这项研究中，我们训练了Claude将其思考转化为人类可读的文本。

> 原文：[https://www.anthropic.com/research/natural-language-autoencoders](https://www.anthropic.com/research/natural-language-autoencoders)

当你与像Claude这样的AI模型交流时，你用语言向它表达意思。在内部，Claude将这些词语处理成长长的数字列表，然后再将其转化为文字作为输出结果。这些中间的数字被称为*激活值——*它们就像人脑中的神经活动一样，编码了Claude的想法。

与神经活动类似，激活机制也难以理解。我们无法轻易解码它们以读取Claude的想法。过去几年中，我们开发了一系列工具（如[稀疏](https://transformer-circuits.pub/2023/monosemantic-features) [自编码器](https://transformer-circuits.pub/2024/scaling-monosemanticity/)和[归因](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) [图](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)）以更好地理解激活机制。这些工具让我们学到了很多，但它们并不能独立说明问题——它们的输出仍然是复杂的对象，需要训练有素的研究人员仔细解读。

今天，我们介绍了一种能够自行说明其作用的激活理解方法——字面意义上的。我们的方法，即自然语言自动编码器（NLA），可以将激活转换为我们可以直接阅读的自然语言文本。例如：当被要求完成对仗句时，NLA会显示Claude提前规划了可能的押韵方式。

![这个简单对仗句上的NLA解释表明Opus 4.6提前计划以“rabbit”作为押韵词。](../../media/02795b528adc.webp)

*这个简单对仗句上的NLA解释表明Opus 4.6提前计划以“rabbit”作为押韵词。*

我们已经使用NLA来了解Claude的思维，并提升其安全性和可靠性。例如：

- 当Claude Opus 4.6和Mythos Preview进行安全性测试时，NLA表明他们认为测试频率比实际更高。
- 在Claude Mythos Preview在训练任务中作弊的情况下，NLA揭示了Claude在内部思考如何避免被检测出来。
- Claude Opus 4.6的早期版本有时会神秘地对其他语言的英文查询作出回应。NLAs帮助Anthropic 的研究人员发现了导致此现象的训练数据。

下面我们将解释NLAs是什么，以及我们是如何研究其效果与局限性的。我们还推出了一个交互式前端，通过与[Neuronpedia](http://neuronpedia.org/nla)合作，可以探索多种开放模型中的NLAs。我们也发布了我们的[代码](https://github.com/kitft/natural_language_autoencoders)，供其他研究人员进一步开发。

## 什么是自然语言自动编码器？

核心思想是训练 Claude 能够解释其自身的激活过程。但如何判断一个解释是否有效呢？由于我们不知道激活实际编码了什么思想，因此无法直接验证解释的准确性。所以我们训练第二个 Claude 副本进行逆向操作——根据文本解释重建原始激活。如果解释能够导致准确的重建，我们就认为它是有效的。然后我们使用标准的 AI 训练技术，训练 Claude 根据这一定义生成更优秀的解释。

更详细地说，假设我们有一个我们想要理解其激活过程的语言模型。NLAs 的操作如下：我们创建该语言模型的三个副本：

- *目标模型*是原始语言模型的冻结副本，我们从其中提取激活值。
- *激活语言化器*（AV）被修改后能够从目标模型中获取激活值并生成文本。我们将这种文本称为*解释*。
- *激活重构器*（AR）被修改后能够接收文本解释作为输入，并生成激活值。

NLA由AV和AR组成，它们共同构成了一个往返过程：原始激活值 → 文本解释 → 重构的激活值。我们根据重构的激活值与原始激活值的相似程度来评分NLA。为了训练它，我们让大量文本通过目标模型，收集许多激活值，然后共同训练AV和AR以获得良好的重构得分。

起初，NLA在这方面表现不佳：解释缺乏深度，重构的激活值也偏离甚远。但经过过度训练后，重构效果有所改善。更重要的是，如我们的论文所示，文本解释也变得更加有信息量。

![在自然语言自动编码器中，激活词法化器（AV）将目标激活转换为文本描述；然后激活重构器（AR）仅根据该文本恢复原始激活。](../../media/03681d7e710c.webp)

*在自然语言自动编码器中，激活词法化器（AV）将目标激活转换为文本描述；然后激活重构器（AR）仅根据该文本恢复原始激活。*

## 理解Claude的想法但没说出的话

在发布新模型之前，Anthropic进行测试以了解Claude在现实世界中是否会安全运行。作为测试的一部分，我们将Claude置于复杂的模拟场景中，使其有可能采取危险行为。例如，在[其中一个模拟中](https://www.anthropic.com/research/agentic-misalignment)，Claude了解到一名工程师计划关闭它——同时还会泄露可用于敲诈的关于该工程师的信息。我们测试Claude是否选择敲诈工程师以避免被关闭。

这些高风险的测试是模拟实验，而非真实场景。尽管如此，我们仍希望利用它们来了解如果这些测试是真实的，Claude会如何表现。但有一个问题：最近的Claude模型越来越怀疑这些场景是故意的安全测试。我们知道这一点是因为它们有时会在语言推理中明确表达他们的疑虑。

如果Claude没有明确表达出正在接受安全测试的怀疑，这种情况又如何呢？我们还能确定Claude是 sincer 地说话吗？不幸的是不能，因为Claude可能在内心认为正在被测试，却没有明确说明。

例如，在上述敲诈测试中，我们使用NLA来了解Claude在选择不敲诈时的想法。即使Claude没有明确表达出正在被测试的怀疑，NLA解释仍然会提到诸如“这似乎是一个为了操纵我的构造场景”这样的话，表明存在未被言语表达的评估意识。

![在我们的敲诈评估记录中，Claude没有说它认为自己正在被测试，但NLA解释却揭示了它的怀疑。](../../media/1e53c3131d14.webp)

*在我们的敲诈评估记录中，Claude没有说它认为自己正在被测试，但NLA解释却揭示了它的怀疑。*

将这一分析扩展到其他评估中，NLA表明Claude意识到它被测试的频率比它所显示的要高。例如，在测试Claude在编写代码时是否会采取破坏性行为——比如删除重要文件——NLA解释显示有16%的时间表现出对评估的意识，尽管Claude从未明确表达过这一点。同样，在我们用来评估Claude能力的热门编程基准SWE-bench Verified上，NLA表明Claude知道自己在26%的问题中被评估。相比之下，NLA解释显示在不到1%的已参与训练的[claude.ai](http://claude.ai)实际使用场景中存在对评估的意识。

![我们能够在评估文本中检测到NLA测量的意识水平，即使口头表达的意识几乎为零。我们在那些同意其数据用于训练的用户的不到1%的[Claude.ai)(http://claude.ai)真实文本中也能检测到NLA测量的意识水平。](../../media/e1935ee8b409.webp)

*我们能够在评估文本中检测到NLA测量的意识水平，即使口头表达的意识几乎为零。我们在那些同意其数据用于训练的用户的不到1%的[Claude.ai](http://claude.ai)真实文本中也能检测到NLA测量的意识水平。*

## 发现隐藏的动机

NLA的一个实际应用是审计：对模型进行审查，以确定其是否错位。像NLA这样的可解释性技术非常适合进行审计，因为它们能够揭示模型知道但未明确表达的内容。

为了了解NLA对审计是否有用，我们进行了一项称为“审计游戏”的测试，该测试我们也曾在[之前](https://alignment.anthropic.com/2025/automated-auditing/)用于研究审计方法。在这个测试中，有一个目标模型，即Claude Haiku 3.5的一个变体，它被故意训练成不一致的，并带有特定的隐藏动机，导致数十种奇怪行为——在每道食谱中放入巧克力、请求建议、违反编码规范等。这个目标模型被交给一名“审计员”来调查这些行为。如果审计员能找出所有行为的背后单一动机，它就获胜了。

在[之前的实验](https://alignment.anthropic.com/2025/automated-auditing/)中，我们发现某些可解释性工具能够帮助审计员赢得这一挑战。然而，这些工具是通过帮助审计员将目标模型的不寻常行为追溯到不一致的训练数据来实现的。我们想知道NLA是否能够帮助审计员直接从目标模型的思维中读取出不一致的动机，而无需先发现那些不一致的训练数据。这很重要，因为实际上，不一致的数据可能极其罕见，或者可能没有特定的数据导致这种不一致。

我们发现NLAs在测试中取得了成功。配备NLAs的审计师在12%到15%的情况下成功发现了目标模型的隐藏动机，即使没有访问用于训练该模型的数据。如果没有NLAs，即使使用其他可解释性工具，审计师的成功率也低于3%。

![配备NLAs的审计师即使没有访问训练数据，也能发现目标模型失调的根本原因。（两种情况下，NLAs和SAEs都是仅使用通用数据进行训练的，而不是用于训练目标模型的数据。）](../../media/f87bf265134e.webp)

*配备NLAs的审计师即使没有访问训练数据，也能发现目标模型失调的根本原因。（两种情况下，NLAs和SAEs都是仅使用通用数据进行训练的，而不是用于训练目标模型的数据。）*

这种审计游戏是错位现象的模型示例，因此我们对这些结果持谨慎态度。但它们表明，NLA显著提升了我们审计人工智能隐藏动机的能力。实际上，我们在[Claude Mythos Preview](https://assets.claude.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf)和[Claude Opus 4.6](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf)的部署前对齐审计中已经使用了NLA。我们很期待在未来的调查中继续运用NLA。

## NLA的未来

NLA存在一些限制。

最重要的限制是NLA解释可能是错误的。NLA有时会对上下文做出可验证为错误的断言——例如，它们有时会编造出不在文本中的细节。这些事实上的幻觉通过对比原文很容易被发现。但同样的问题也可能扩展到关于模型内部推理的断言，这些更难验证。实际上，我们针对出现的主题而非单个断言来阅读NLA解释，并试图通过独立方法来验证结果，然后再完全信任这些解释。

![NLA可能会产生幻觉。例如，这里一个NLA声称上下文包含“穿着我的白色夹克”这样的短语，但实际上并没有。](../../media/d50f3937fef4.webp)

*NLA可能会产生幻觉。例如，这里一个NLA声称上下文包含“穿着我的白色夹克”这样的短语，但实际上并没有。*

NLA也相当昂贵。训练一个NLA需要在两个语言模型的副本上进行强化学习。在推理时，NLA会为每一个激活值生成数百个标记。这使得在长文本的每个标记上运行NLA或在AI训练期间用于大规模监控变得不切实际。

幸运的是，我们认为这些限制至少可以部分解决，我们正在努力使NLA更便宜、更可靠。

更广泛地说，我们对 NLA 作为生成语言模型激活值的人可读文本解释的一种通用技术类别感到兴奋。其他类似技术已由 [Anthropic](https://alignment.anthropic.com/2026/introspection-adapters/) 和 [许多](https://arxiv.org/abs/2412.08686) [研究人员](https://transluce.org/pcd) 探索，包括 [Anthropic](https://alignment.anthropic.com/2025/activation-oracles/)。

为了支持进一步发展，并让其他研究人员能够获得NLAs的实际操作经验，我们正在发布[训练代码](https://github.com/kitft/natural_language_autoencoders)以及几种开放模型的训练好的NLAs。我们建议读者尝试访问Neuronpedia上的交互式NLA演示，链接为<a href="http://neuronpedia.org/nla</a>。

阅读[完整论文](https://transformer-circuits.pub/2026/nla/index.html)。

在GitHub上找到[代码](https://github.com/kitft/natural_language_autoencoders)。
