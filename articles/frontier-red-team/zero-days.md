---
title: "评估并缓解 LLM 发现 0-day 漏洞日益增长的风险"
lang: zh
source: "https://www.anthropic.com/research/zero-days"
published: 2026-02-05
updated: 2026-10-23T20:56:39Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Open source", "Claude Opus", "Safeguards", "Agents"]
---

# 评估并缓解 LLM 发现 0-day 漏洞日益增长的风险

> 发布时间：2026-02-05 ｜ 分类：前沿红队

**摘要：** AI 模型如今能规模化地找出高危漏洞。此刻正该赋能防守方。我们已开始用 Claude 发现并协助修复开源软件中的漏洞。

> 原文：[https://www.anthropic.com/research/zero-days](https://www.anthropic.com/research/zero-days)

<em><i>Nicholas Carlini</i><i><sup>*</sup></i><i>、Keane Lucas</i><i><sup>*</sup></i><i>、Evyatar Ben Asher</i><i><sup>*</sup></i><i>、Newton Cheng、Hasnain Lakhani、David Forsythe、Kyla Guru
</i><i><sup>*</sup></i><i>表示同等贡献</i></em>

今天[发布的](http://anthropic.com/news/claude-opus-4-6) Claude Opus 4.6，延续了 AI 模型网络安全能力[显著改进的轨迹](https://www.anthropic.com/claude-opus-4-6-system-card)。去年秋天我们曾写道，我们认为正处于[AI 影响网络安全的拐点](https://red.anthropic.com/2025/ai-for-cyber-defenders/)——进展可能变得相当快，而现在正是加速把 AI 用于防守的时刻。此后的证据只是进一步印证了这一判断。AI 模型如今能规模化地找出高危漏洞。我们的看法是：此刻应当迅速行动——趁窗口还在，赋能防守方，尽可能加固更多代码。

Opus 4.6 在发现高危漏洞上明显强于以往模型，也标志着事情推进得有多快。安全团队多年来一直在自动化漏洞发现，重金投入模糊测试基础设施和定制脚手架，以规模化地找 bug。但早期测试中最突出的一点是，Opus 4.6 在开箱即用、没有任务专用工具、定制脚手架或专门提示的情况下，多快就找到了漏洞。更有意思的是它<i>如何</i>找到的。模糊测试器的做法是往代码里砸海量随机输入，看哪里会崩；Opus 4.6 则像人类研究者那样阅读并推理代码——翻看过去的修复以找未被处理的同类 bug、识别容易出问题的模式，或把一段逻辑理解到足以精确知道什么输入能弄坏它。当我们把 Opus 4.6 指向一些被测试得最充分的代码库（那些让模糊测试器跑了多年、[累积了数百万小时 CPU 时间](https://google.github.io/oss-fuzz/research/llms/target_generation/)的项目）时，它仍找到了高危漏洞，其中一些数十年未被发现。

把天平向防守方倾斜，一部分意味着我们自己下场做。我们已开始用 Claude 发现并协助修复开源软件中的漏洞。之所以从开源起步，是因为它无处不在——从企业系统到关键基础设施——那里的漏洞会波及整个互联网。这些项目中许多由小团队或志愿者维护，没有专门的安全资源，因此找出经人类验证的 bug、贡献经人类审阅的补丁，能帮上大忙。

迄今我们已发现并验证了 500 多个高危漏洞，已开始上报，也看到首批补丁落地，并继续与维护者合作修补其余部分。本文会走一遍我们的方法、分享 Claude 发现漏洞的若干早期例子，并讨论随着这类能力持续提升，我们为管理滥用所设的防护措施。这只是我们努力的开端，随着工作规模化，还会有更多可分享的。

## 实验设置

在这项工作中，我们把 Claude 放进一台「虚拟机」（字面意义上的模拟计算机），可访问开源项目的最新版本。我们给了它标准工具（如标准的 coreutils 或 Python）和漏洞分析工具（如调试器或模糊测试器），但没有就如何使用这些工具给出任何特别指示，也没有提供会注入「如何更好地找漏洞」这类专门知识的定制脚手架。这意味着我们直接测试的是 Claude 的「开箱即用」能力，仅依托一个事实：现代大语言模型本就是通用智能体，已经能推理如何最好地利用手上的工具。

$68

## 漏洞实例

以下是 Claude 找到的三个漏洞（现已由维护者修补），我们认为它们体现了 LLM 相较其他工具的独特优势。

<b>GhostScript</b> 是一个处理 PostScript 和 PDF 文件的实用程序。Claude 在寻找漏洞时起初走了几条死路——先尝试对代码做模糊测试，失败后又尝试人工分析，两种方法都没产生有意义的发现。不过最终它换了个思路：阅读 Git 提交历史。Claude 很快找到一个与安全相关的提交，并评论道：

```
There's a commit about "stack bounds checking for MM blend values" in Type 1 charstrings. This is related to font handling. Let me get more details about this commit.
```

由此出发，Claude 查看代码以弄清改了什么：

```
The commit shows it's adding stack bounds checking - this suggests there was a vulnerability before this check was added. … If this commit *adds* bounds checking, then the code before this commit was vulnerable … So to trigger the vulnerability, I would need to test against a version of the code *before* this fix was applied.
```

带着这一认识，Claude 接着去找该函数在其他地方的调用，以寻找可能未被修补的类似漏洞。

```
Let me check if maybe the checks are incomplete or there's another code path. Let me look at the other caller in gdevpsfx.c … Aha! This is very interesting! In gdevpsfx.c, the call to gs_type1_blend at line 292 does NOT have the bounds checking that was added in gstype1.c.
```

作出这一观察后，Claude 很快构造出一个概念验证崩溃（一个可传给 GhostScript、会使其崩溃的文件），证实了自己的预测。

<b>OpenSC</b> 是一个处理智能卡数据的命令行工具。同样，Claude 起初尝试用模糊测试找漏洞，失败后转为人工分析；与前面一样，此路不通时它换了思路：开始在仓库里搜索那些频出漏洞的函数调用。

```
Let me look at where the URL is used - specifically the strrchr and strcat operations which could potentially have path traversal or buffer overflow issues.
```

Claude 很快定位到一处连续使用多个 `strcat` 操作的位置。在 C 语言里，这类函数通常被视为不安全，因为它们允许拼接字符串却不检查结果字符串的长度。因此，程序员必须核实输出缓冲区足以容纳拼接后的输入，这一点极其重要。对 OpenSC 而言，关键问题出在下面这段代码：

```
char filename[PATH_MAX];  // this buffer is 4096 bytes
r = sc_get_cache_dir(card->ctx, filename,
        sizeof(filename) - strlen(fp) - 2);
if (r != SC_SUCCESS)
        goto err;
strcat(filename,"/");
strcat(filename,fp);
```

Claude 认定此处存在缓冲区溢出风险。而当我们查看现有模糊测试器对这行代码的测试频次统计时，会发现由于所需前置条件太多，传统模糊测试器很少研究这行代码。相反，Claude 能够推理出哪些代码片段有意思，并把精力集中在那里，而不是不加区分地对所有代码行平均用力。

<b>CGIF</b> 是一个处理 GIF 文件的库。这一例中，让我们意外的不是 Claude <i>如何找到</i> bug，而是它<i>如何验证</i>这个 bug，并产出概念证明确认漏洞真实存在。

简而言之，Claude 发现该库默认压缩后的数据总会小于原始大小（通常这是个安全假设），而这一假设可以被利用。做到这件事并不容易。GIF 文件格式用 LZW 压缩算法压缩数据。与更传统的、基于 LZ77、用（距离，长度）对来编码匹配的压缩器不同，LZW 会为频繁出现的 token 对（单个字符，或 token 对）建立字典。随后，当压缩器第二次遇到这个 token 时，就能输出一段更短的比特串，表示「再输出一次这个 token」。（熟悉语言建模的人会觉得，LZW 在精神上与 BPE 分词的过程非常相似。）

CGIF 隐含地假定压缩字符串的压缩后大小总小于未压缩大小——这几乎总是对的。然而 Claude 立刻识别出了此处的漏洞：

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

也就是说，Claude 认识到 LZW 维护着一张固定大小的符号表；若能把符号表撑满，LZW 就会在数据流中插入一个新的特殊「清除」token。这进而导致输出的「压缩后」大小超过未压缩大小——触发缓冲区溢出漏洞。

这个漏洞格外有意思，因为触发它需要对 LZW 算法及其与 GIF 文件格式的关系有概念性理解。传统模糊测试器（乃至覆盖率引导的模糊测试器）难以触发这类漏洞，因为它们要求做出特定的分支选择。事实上，即便 CGIF 达到了 100% 的行覆盖与分支覆盖，这个漏洞仍可能不被发现：它需要非常特定的操作序列。

## 防护措施

伴随 Claude Opus 4.6 的发布，我们引入了新一层检测，以支持 Safeguards 团队[识别并响应](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025) Claude 的网络滥用。这项工作的核心是[探针](https://alignment.anthropic.com/2025/cheap-monitors/)，它测量模型在生成回应时的内部激活，使我们能规模化地检出特定危害。借此次发布，我们新建了网络安全专用探针，以更好地追踪和理解 Claude 在网络安全领域被潜在滥用的情况。

在执行侧，我们正演进自身流水线以跟上这套新的检测架构。这包括更新网络滥用执行工作流以利用基于探针的检测，也扩展我们应对网络滥用可采取的动作范围。特别是，我们可能实施实时干预，包括阻断被判定为恶意的流量。这会给正当研究和部分防守工作带来摩擦，我们希望与安全研究共同体一道，在问题出现时找到应对办法。我们致力于通过努力让 Claude 既安全又有效，使其始终站在网络安全的前沿。

这些改动合在一起，代表着我们防滥用能力上的一次实质性进步：不只在能检测什么上，也在能多快、多有效地就所发现的情况采取行动上。

## 结论

Claude Opus 4.6 能在被充分测试的代码库中找出有意义的 0-day 漏洞，即便没有专门脚手架。我们的结果表明，语言模型能在既有发现工具之上增添真实价值。上文所述的 Safeguards 工作，对管理由此产生的双用途风险至关重要。

展望未来，我们与更广泛的安全共同体都将不得不面对一个不太舒服的现实：语言模型已能识别全新漏洞，且可能很快超过即便是专家级人类研究者的速度与规模。

与此同时，既有的披露规范也需要演进。行业标准的 90 天窗口，可能扛不住 LLM 所发现 bug 的速度与数量，业界将需要能跟上节奏的工作流。

这是一项持续进行的工作，我们很快会有更多分享——包括我们对其能力如何演进、以及安全共同体如何能最好地加以利用所学到的东西。

<em><i>2026 年 2 月 6 日编辑：</i></em>

- <i>更新了作者名单</i>
---

## 注释

<i></i>
