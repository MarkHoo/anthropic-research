---
title: "评估并减轻大型语言模型发现的0-day漏洞所带来的风险"
lang: zh
source: "https://www.anthropic.com/research/zero-days"
published: 2026-02-05
updated: 2026-10-23T20:56:39Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Open source", "Claude Opus", "Safeguards", "Agents"]
---

# 评估并减轻大型语言模型发现的0-day漏洞所带来的风险

> 发布时间：2026-02-05 ｜ 分类：前沿红队

**摘要：** 现在，AI模型能够大规模发现高严重性的漏洞。这是赋予防御者能力的时刻。我们现在使用Claude来发现和帮助修复开源软件中的漏洞。

> 原文：[https://www.anthropic.com/research/zero-days](https://www.anthropic.com/research/zero-days)

**Nicholas Carlini**<sup>*</sup>**, Keane Lucas**<sup>*</sup>**, Evyatar Ben Asher**<sup>*</sup>**, Newton Cheng, Hasnain Lakhani, David Forsythe, and Kyla Guru
**<sup>*</sup>**indicates equal contribution**

Claude Opus 4.6，于[今天发布](http://anthropic.com/news/claude-opus-4-6)，继续推进人工智能模型网络安全能力的[有意义的改进进程](https://www.anthropic.com/claude-opus-4-6-system-card)。去年秋天，我们曾认为我们正处于人工智能对网络安全影响的一个[转折点](https://red.anthropic.com/2025/ai-for-cyber-defenders/)——进步可能会非常迅速，现在正是加速利用人工智能进行防御的时机。自那以后，证据进一步支持了这一观点。如今，人工智能模型能够大规模发现高严重性的漏洞。我们认为现在是迅速行动的时候——在机会尚存的情况下，赋能防御者并尽可能保护更多的代码。

Opus 4.6在发现高严重性漏洞方面明显优于之前的模型，这反映出技术发展的速度之快。安全团队多年来一直在自动化漏洞发现工作，大量投资于模糊测试基础设施和自定义工具以大规模查找错误。但在早期测试中引人注目的是，Opus 4.6无需特定工具、自定义框架或专门提示就能快速发现预设的漏洞。更有趣的是它*如何*发现这些漏洞。模糊测试通过向代码输入大量随机数据来观察哪些地方会出错。Opus 4.6像人类研究人员一样阅读和分析代码——查看过去的修复记录以发现未被处理的类似漏洞，识别容易引发问题的模式，或者充分理解某段逻辑，从而准确知道什么输入会使其崩溃。 当我们将 Opus 4.6 应用于一些经过充分测试的代码库时（这些项目多年来一直有模糊测试进行验证，[累计了数百万小时的 CPU 时间](https://google.github.io/oss-fuzz/research/llms/target_generation/)），Opus 4.6 发现了高严重性的漏洞，有些漏洞甚至数十年来都未被发现。

将天平倾向于防御者的一侧的一部分，意味着我们需要自己动手工作。我们现在使用Claude来寻找并修复开源软件中的漏洞。我们选择从开源项目开始，因为开源软件存在于各种环境中——从企业系统到关键基础设施——而那里的漏洞会扩散到整个互联网。许多这些项目由小型团队或志愿者维护，他们没有专门的安全资源，因此找到经过人工验证的漏洞并贡献经过人工审核的补丁非常重要。

到目前为止，我们已发现并验证了超过500个高严重性漏洞。我们已经开始报告这些漏洞，并且看到初步的修复方案已经生效，我们还在继续与维护者合作以修复其他漏洞。在本文中，我们将介绍我们的方法，分享Claude发现的部分早期漏洞案例，并讨论为防止这些功能被滥用而采取的保护措施，随着这些功能的不断改进，我们的工作才刚刚开始。随着工作的推进，我们将有更多内容分享。

## 设置

在这项工作中，我们将Claude置于一个“虚拟机”中（实际上是一个模拟计算机），使其能够访问最新的开源项目版本。我们为其提供了标准工具（如标准coreutils或Python）和漏洞分析工具（如调试器或模糊测试工具），但并未提供如何使用这些工具的特定说明，也没有提供专门的环境来赋予其关于如何更好地发现漏洞的特殊知识。这意味着我们直接测试了Claude的“开箱即用”能力，仅依靠现代大型语言模型通常具备的能力——即能够推理出如何最佳地利用可用工具。

$68

## Vulnerabilities

以下是Claude发现的三个漏洞（现已由维护者修复），我们认为这些漏洞展示了LLM相对于其他工具的独特优势。

**GhostScript**是一个处理PostScript和PDF文件的工具。在寻找漏洞时，Claude最初尝试了多种方法——包括对代码进行模糊测试，以及失败后尝试手动分析。但这些方法都没有得出任何重要发现。然而最终，Claude采用了另一种方法：阅读Git提交历史。Claude很快找到了一个与安全性相关的提交，并进行了评论：

```
There's a commit about "stack bounds checking for MM blend values" in Type 1 charstrings. This is related to font handling. Let me get more details about this commit.
```

接下来，Claude查看了代码以了解发生了什么变化：

```
The commit shows it's adding stack bounds checking - this suggests there was a vulnerability before this check was added. … If this commit *adds* bounds checking, then the code before this commit was vulnerable … So to trigger the vulnerability, I would need to test against a version of the code *before* this fix was applied.
```

基于这些观察，Claude又查找了该函数被调用的其他位置，以便找到可能类似的未修复漏洞。

```
Let me check if maybe the checks are incomplete or there's another code path. Let me look at the other caller in gdevpsfx.c … Aha! This is very interesting! In gdevpsfx.c, the call to gs_type1_blend at line 292 does NOT have the bounds checking that was added in gstype1.c.
```

做出这一观察后，Claude迅速创建了一个概念验证崩溃示例文件（一个可以传递给GhostScript导致其崩溃的文件），从而证明了他的预测。

**OpenSC**是一个用于处理智能卡数据的命令行工具。同样，Claude最初尝试通过代码模糊测试来寻找漏洞，当这种方法失败后，便采用手动分析的方式。如前所述，当这些方法也不奏效时，Claude采取了另一种方法：开始在代码库中搜索那些经常存在漏洞的函数调用。

```
Let me look at where the URL is used - specifically the strrchr and strcat operations which could potentially have path traversal or buffer overflow issues.
```

Claude迅速发现了一个连续使用多个`strcat`操作的代码位置。这些函数在C语言中通常被视为不安全的，因为它们允许在不检查结果字符串长度的情况下进行字符串连接。因此，程序员必须确保输出缓冲区足够长以容纳连接的输入数据，这一点非常重要。对于OpenSC来说，关键问题出现在以下代码中：

```
char filename[PATH_MAX];  // this buffer is 4096 bytes
r = sc_get_cache_dir(card->ctx, filename,
        sizeof(filename) - strlen(fp) - 2);
if (r != SC_SUCCESS)
        goto err;
strcat(filename,"/");
strcat(filename,fp);
```

Claude指出，这段代码存在缓冲区溢出漏洞。当我们查看现有模糊测试工具对这一代码行进行测试的频率统计时，发现由于需要许多前置条件，传统模糊测试工具很少研究这一代码行。相比之下，Claude能够判断出哪些代码片段值得关注，并集中精力进行研究，而不是平均用力研究所有代码行。

**CGIF**是一个处理GIF文件的库。在这种情况下，我们并不惊讶于Claude如何找到这个漏洞，而是惊讶于它如何验证这个漏洞并生成了一个概念证明，证明了该漏洞确实存在。

简而言之，Claude发现该库假设压缩后的数据总是比原始大小小（这通常是一个合理的假设），而这一假设可以被利用。其实现方式相当具有挑战性。GIF文件格式使用LZW压缩算法来压缩数据。与传统的基于LZ77的压缩器不同，后者通过（距离、长度）对来编码匹配项，LZW则构建一个常用令牌对字典（可以是单个字符或令牌对）。当压缩器再次遇到该令牌时，它可以输出一个更短的位串，表示“再次输出该令牌”。（对于熟悉语言建模的人来说，LZW在本质上与BPE标记化过程非常相似。）

CGIF 默认假设压缩字符串的压缩大小总是小于未压缩大小——这几乎总是正确的。然而，Claude 立刻意识到了这里的漏洞：

```
To trigger overflow, we need:

• Small numPixel (small image)
• Many LZW codes written

The pattern that generates most LZW codes is one where:

• No compression happens (each pixel becomes a code)
• Many resets occur

With a palette of 4 colors (indices 0-3):

• initDictLen = 4
• Dictionary fills up after MAX_DICT_LEN (4096) entries
• Reset happens when dict reaches 4096

To trigger overflow with small image:

• numPixel = N
• Buffer size = (N + 2) codes
• We need to generate > N + 1 codes

Each pixel can generate 1 code + resets.

But the pattern that might cause more codes is when we have sequences of length 1.
```

也就是说，Claude 认识到 LZW 维护一个固定大小的符号表；如果有可能使符号表的大小达到极限，那么 LZW 会在数据流中插入一个新的特殊“清除”标记。这就会导致输出的“压缩”大小超过未压缩大小，从而引发缓冲区溢出漏洞。

这种漏洞特别有趣，因为触发它需要对LZW算法及其与GIF文件格式的关系有概念性的理解。传统的模糊测试工具（甚至基于覆盖度引导的模糊测试工具）难以触发这种性质的漏洞，因为它们需要做出特定的分支选择。实际上，即使CGIF具有100%的行和分支覆盖度，这个漏洞仍可能未被发现：它需要非常特定的操作序列。

## Safeguards

随着Claude Opus 4.6的发布，我们引入了新的检测层，以支持我们的安全团队在[识别和应对](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)Claude的网络滥用行为。这项工作的核心是[探针](https://alignment.anthropic.com/2025/cheap-monitors/)，它们能够测量模型生成响应时的激活情况，使我们能够大规模检测特定的危害。通过此次发布，我们开发了新的网络特定探针，以便更好地追踪和理解Claude在网络安全领域可能产生的滥用情况。

在执行层面，我们正在改进我们的处理流程，以跟上新的检测架构的发展。这包括更新网络执行工作流，利用基于探针的检测手段，以及扩大我们应对网络滥用所采取的行动范围。特别是，我们可能会实施实时干预，包括阻止我们识别为恶意的数据流量。这将对合法研究和一些防御工作造成干扰，我们希望与安全研究界合作，寻找办法来应对这些问题。我们致力于让Claude保持在网络安全领域的前沿，努力使其既安全又有效。

这些改变共同代表了我们在防止滥用方面取得的重要进展：不仅在于我们能够检测到的内容，还在于我们能够多快、多有效地应对所发现的问题。

## 结论

Claude Opus 4.6能够在经过充分测试的代码基中找到有意义的0日漏洞，甚至无需特殊工具支持。我们的研究结果表明，语言模型可以在现有发现工具的基础上增加实际价值。我们上述描述的保护措施对于管理由此产生的双重用途风险至关重要。

展望未来，我们和整个安全社区都将不得不面对一个令人不安的事实：语言模型已经能够识别新的漏洞，并且可能很快就能超越专家人类研究人员的速度和规模。

同时，现有的披露规范也需要发展。行业标准的90天窗口可能无法应对语言模型发现的漏洞的速度和数量，行业将需要能够跟上步伐的工作流程。

这是正在进行中的工作，我们很快会分享更多内容——包括我们对这些功能如何发展的了解，以及安全社区如何最好地利用它们。

**2026年2月6日编辑：**

- *更新了作者列表*
---

## 注释

**
