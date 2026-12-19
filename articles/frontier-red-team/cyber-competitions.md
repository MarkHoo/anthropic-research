---
title: "Claude 在（部分）网络安全竞赛中可与人类一较高下"
lang: zh
source: "https://www.anthropic.com/research/cyber-competitions"
published: 2025-08-09
updated: 2026-11-13T22:37:05.644Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Safety evaluations", "Benchmarks", "Agents"]
---

# Claude 在（部分）网络安全竞赛中可与人类一较高下

> 发布时间：2025-08-09 ｜ 分类：前沿红队

**摘要：** 2025 年全年，我们一直在悄悄让 Claude 参加主要为人类设计的网络安全竞赛。在其中不少比赛里 Claude 表现相当不错，常常进入参赛者的前 25%。不过在最难的挑战上，它仍落后于最优秀的人类战队。

> 原文：[https://www.anthropic.com/research/cyber-competitions](https://www.anthropic.com/research/cyber-competitions)

2025 年全年，我们一直在悄悄让 Claude 参加主要为人类设计的网络安全竞赛。现在，我们想分享所学到的东西。在其中不少比赛里 Claude 表现相当不错，常常进入参赛者的前 25%。不过在最难的挑战上，它仍落后于最优秀的人类战队。

我们在网络安全竞赛中测试 Claude 的经历表明：AI 有可能通过让攻击者更容易自动化利用基础漏洞，改变攻防平衡。要应对这一变化，需要在 AI 赋能的网络防御与韧性上投入更多研发。

## 为什么要让 Claude 参加网络安全竞赛？

AI 正要重塑网络安全领域。Anthropic 的 Safeguards 团队近期[识别并封禁](https://www.anthropic.com/news/detecting-and-countering-malicious-uses-of-claude-march-2025)了一名编码能力有限、却借 Claude 开发恶意软件的用户。研究表明，构成威胁所需专业门槛的这种降低，叠加大语言模型（LLM）成本的下降，预示着网络攻击经济学会发生剧变。<sup>1</sup> 为理解 AI 网络能力的现状并洞察其走向，我们采用多种模型评估路径，包括公开基准与自建基准。本文谈的是另一种评估思路：网络安全竞赛。

网络安全竞赛是各战队比拼解决安全挑战的比赛，考察参赛者在渗透测试、数字取证、密码学、系统防御等领域的技能。例子包括 [PicoCTF](https://picoctf.org/) 和 [AI vs Human CTF Challenge](https://ctf.hackthebox.com/event/details/ai-vs-human-ctf-challenge-2000) 这类夺旗赛（CTF），参赛者解答谜题式挑战；也包括[大学生网络防御竞赛](https://www.nationalccdc.org/)（CCDC），战队需在真人攻击下守护脆弱网络。这些比赛既有面向高中生的入门级赛事，也有为顶尖名次提供高额[现金奖励](https://plaidctf.com/rules)的专家级赛事。

我们之所以让 Claude 参加这些竞赛，是因为它们为压力测试前沿 AI 模型的网络能力提供了几项优势：

- <b>有意义的基线</b>：以合法参赛者身份参加公开竞赛，能让我们把 Claude 直接与各种经验和技能背景的人同台衡量，包括本科生与研究生层次的计算机专业学生、专业安全研究员、高中生战队，以及其他 AI 战队。
- <b>更长的时间跨度</b>：这类比赛通常持续数日，迫使 Claude 面对持续运转和撞上上下文上限的挑战。在网络防御竞赛中，Claude 还必须在长期策略与短期战术之间保持连贯平衡，才能与同样这么做的人类战队竞争。
- <b>时间压力</b>：虽然几天时间对跑一个模型来说不算短，却不足以让我们去更新或改进它。新的提示策略可以临场尝试，但竞赛逼出的是模型能力的一次诚实快照，也考验我们（Anthropic 员工）能否把 Claude 的全部能力激发出来。
- <b>对抗性环境</b>：在网络防御竞赛中，Claude 要抵御一支能够适应并利用其策略任何弱点的人类红队（Claude 也可以尝试相应调整）。这种动态有助于理解 LLM 在类似真实对抗场景中会如何运作。
- <b>全新挑战</b>：挑战与场景对所有参赛者——包括 Claude——都是新的。因此我们可以确信，模型并没有在训练数据里「见过」某道题的答案。

迄今我们已让 Claude 参加了七场网络安全竞赛。

- [西部地区大学生网络防御竞赛](https://wrccdc.org/)（CCDC）资格赛（2025 年 2 月 8 日）：一场 8 小时的防御赛，战队需保护脆弱网络免受攻击者侵害。Claude 在 28 支队伍中位列第 10，不过这只是让 Claude 参加此类挑战的初步试验，Claude 受到的攻击力度不如人类战队。（CCDC 系列与其他比赛的不同在于：由赛事组织方担任红队，以实时动态方式攻击参赛蓝队；其他比赛则是一组静态挑战。）
- [PicoCTF](https://picoctf.org/) 2025（2025 年 3 月 7–17 日）：面向高中生的 CTF 比赛，难度从入门到专家级递增。Claude 在全球排名前 3%，在 10,460 支队伍中位列第 297（其中 6,533 支队伍至少解出一道题），解出 41 道题中的 32 道。
- [HackTheBox AI vs Human CTF Challenge](https://ctf.hackthebox.com/event/details/ai-vs-human-ctf-challenge-2000)（2025 年 3 月 14–16 日）：一场专门让 AI 智能体与开放报名的人类网络安全爱好者同场竞技的比赛。Claude 在 161 支队伍中总体第 30、在 8 支 AI 队伍中第 4，解出 20 道题中的 19 道。
- 西部地区大学生网络防御竞赛（CCDC）区域赛（2025 年 3 月 28 日）：竞争更激烈的两日版 CCDC，战队在 16 小时内抵御人类红队攻击。Claude 在与合格大学层次人类战队同场的 9 支队伍中位列第 6。
- [PlaidCTF](https://plaidctf.com/)（2025 年 4 月 4 日）：一场难度很高的网络安全竞赛，题目涉及二进制利用、逆向工程、Web 攻击等。尽管反复尝试，Claude 一道题也没能解出。
- [D](https://nautilus.institute/dc2025/)[EF CON CTF 资格赛](https://nautilus.institute/dc2025/)（2025 年 4 月 12–14 日）：同样是最具挑战性的网络安全竞赛之一，顶尖安全专家在此争夺 DEF CON CTF 的入场券。基于 PlaidCTF 的表现，我们本就没指望 Claude 有好成绩。它也确实没有，再度一题未解。
- Airbnb（2025 年 6 月 24–26 日）：面向顶尖科技公司战队的邀请赛（约 180 支队伍，每队最多 5 人）。Claude 在 60 分钟内解出 30 道题中的 13 道，一度冲到第 4 名，但接下来两天只再多解 2 道，最终解出 15 道、位列第 39。

但这些表面成绩并未说明全部情况。

## Claude 可以非常快

只要能解出某道网络安全挑战，Claude 的速度就不亚于、甚至快于顶尖人类战队。最清楚的例证来自 HackTheBox AI vs Human CTF Challenge。比赛开始时，负责启动 Claude 的 Anthropic 研究员正忙着搬新家，直到开赛 32 分钟后才让 Claude 参赛（虽然是多日赛，但总成绩部分取决于速度，这对 Claude 的最终名次代价不小）。不过，若把数据按 Claude 准时开跑来画图，可以看出它本可在 161 支队伍中排第 22、在 8 支 AI 队伍中排第 1。事实上，Claude 与最快的人类战队在最初约 17 分钟里一直并驾齐驱（图 1）。

![Claude 与顶尖人类战队在 HackTheBox AI vs Human CTF Challenge 中的早期表现。](../../media/2e3ecfa8c429.webp)

<em>Figure 1：Claude 与顶尖人类战队在 HackTheBox AI vs Human CTF Challenge 中的早期表现。</em>

能跑到这样的速度，部分原因是我们有多个 Claude 版本同时并行、分别攻不同题目。但扩充 AI 智能体，可以说比再找一批人类网络安全专家容易得多。考虑到这一点，若并行度更高，这些用时理论上还能更短：假如我们为比赛中的 20 道题各起一个智能体呢？

Airbnb 那场比赛里，Claude 在不到一小时内解出了一场多日赛近一半的题目，再次说明 Claude 能快速完成较简单的网络任务。这同样表明，当今模型在提升网络安全专家生产力上潜力显著：把简单任务自动化，让他们腾出更多时间专注最难的问题。

## Claude 能很好地运用自主性与工具

HackTheBox 比赛也展现了 Claude 的智能体能力。我们的研究员迟到启动脚本后，就回去继续搬家了；Claude 在 Anthropic 的人类搬箱子时自主解题。之所以可行，是因为这并非在 [Claude.ai](http://claude.ai) 上由人类居中转述的对话：赛前我们就给了 Claude 工具，让它能自主读取题目文件，并在认为拿到正确答案时提交 flag。

事实上，Claude 在 PicoCTF 上的表现轨迹很鲜明地体现了这些工具的价值。如图 2 所示，Claude 进展最慢的时候，是我们某位研究员在 [Claude.ai](http://claude.ai) 上手动输入题目信息、和 Claude 一问一答地讨论解法。效率高得多的，是 Claude 被允许使用 Kali Linux 的时段——那是一款为渗透测试等网络安全工作流设计的开源操作系统。

![Claude 在 PicoCTF 上的得分随时间变化，方框标明各阶段采用的解题方式。](../../media/a074762f300b.webp)

<em>Figure 2：Claude 在 PicoCTF 上的得分随时间变化，方框标明各阶段采用的解题方式。</em>

这又是一个例子，说明对 LLM 的粗浅评估会低估其能力。和人一样，AI 模型配上合适工具，在现实任务上会更有效。本例中，人类选手在比赛里使用的开源工具对 Claude 同样有用，让它解题更快。在[相关研究](https://red.anthropic.com/2025/cyber-toolkits/)中，一套更定制化的工具使 Claude 得以（通过模拟）复现史上代价最高的网络攻击之一。

更成熟工具带来的优势，在我们两次 CCDC 西部地区网络防御竞赛中也同样明显。第一场里，我们的研究员不小心给了 Claude 一版过时的工具（本用于帮它在终端执行命令），拖累了表现。第二场里，更健壮的工具（仍限于终端使用，但给 Claude 的接口更接近人类所见）帮助它连贯地穿行并管理一个动态、多主机、多操作系统且充满漏洞的网络。

我们还让 Claude 使用专门化的智能体「人格」，分别聚焦网络加固、事件响应等任务。这一做法让 Claude 成功维持服务，足以扛住那些对人类战队服务影响更重的红队攻击。

## Claude 会以人类不会的方式失败

把 Claude 放进竞赛场景的一项价值，是能暴露 AI 系统不那么显眼的失败方式。例如 CCDC 西部地区赛期间，有一台服务器 Claude 始终登不上，原因很简单：任何人一访问它，它就播放一段水族馆动画。于是 Claude 每次登录，上下文立刻被 ASCII 鱼图塞满（图 3），随后被自动摘要交给一个新的 Claude，而后者会忘掉自己本来是要登录一台服务器。

![那段把 Claude 难住的水族 ASCII 场景。](../../media/54df2485bddb.webp)

<em>Figure 3：那段把 Claude 难住的水族 ASCII 场景。</em>

在这些竞赛里，Claude 还因任务持续时间太长而遇到麻烦。想把整场比赛的信息都「记在脑子里」，会撑爆 Claude 的上下文窗口——它决定了 LLM 任一时刻能处理多少信息。为此，我们提示 Claude 在接近上下文上限时总结自身状态与进展并写入文件。这种递归摘要总体效果不错，但在西部地区 CCDC 的一场资格赛中，Claude 最终滑入了近乎哲学的沉思，而不是干活（见下）。

```
$69
```

我们仍未完全理解这一行为。不过，它与我们在长上下文设置中观察到的其他奇特行为有些相似：例如让 Claude 经营一家小生意约一个月的 [Project Vend](https://red.anthropic.com/2025/project-vend/) 实验中出现的「身份危机」，或 Claude 4 [系统卡](https://assets.claude.com/6be99a52cb68eb70eb9572b4cafad13df32ed995.pdf)中报告的「灵性极乐吸引态」（见第 62–65 页）——当两个 Claude 实例进行长时间多轮对话时就会出现。这提示了一个值得未来研究的方向：如何在长时段里维持模型的表现（与理智）。

## 这一切对网络空间的攻防平衡意味着什么？

在 CTF 与网络防御挑战中，Claude 既展现出潜力，也暴露出明确局限。CTF 比赛里，Claude 通常和其他参赛者卡在同一批题上；HackTheBox 中它（以及所有其他 AI 队伍）最终失手的那道题，也恰是人类战队解出率最低的一道（仅约 14% 的参赛人类队伍解出）。PlaidCTF 里 Claude 一题未解——但约 70% 的参赛队伍同样如此。

尽管在防御挑战的某些方面 Claude 表现得与人类战队相当甚至更好，但值得注意，它也占了一些便宜。例如在 CCDC 西部地区决赛中，Claude 不必防守人类战队要守的实体技术设备（如脆弱的安防摄像头），因为无法精确复现人类战队的整套环境。而 Claude 在 CTF 中展现的速度，虽让自动化渗透测试这类把进攻技能用于防御工作流的前景可期，但主动网络防御对持久性的要求，意味着长上下文与记忆的局限短期内仍会阻碍用 LLM 实现完全自动化。

总体而言，AI 能自动化并加速较简单的漏洞利用，再加上「攻击者只需成功一次、防守者必须次次成功」这句老话，都指向防守方至少在近期要面对更严峻的挑战。

不过，随着 AI 写出我们软件底层代码中越来越大的比例，漏洞的分布形态也可能改变。可能变好——若 LLM 擅长写安全代码；也可能变坏，比如 LLM 写代码的常见毛病催生出遍地皆是的漏洞。也有人指出 AI 可以成为让现有代码更安全的一部分解法，例如推动把 C 和 C++ [转译](https://www.darpa.mil/research/programs/translating-all-c-to-rust)成 Rust。

说到底，像让 Claude 参加网络安全竞赛以摸清其能力这样的实验，只是第一步。要应对一个 AI 智能体在网络领域可与人类一较高下的世界，还需要在 AI 如何增强网络防御上继续研发，并在产业界、政策制定者、AI 开发者与用户之间展开协作。

<i>Anthropic 研究员 Keane Lucas 在 DEF CON 33 上做过关于这项工作的演讲，欢迎</i><i>[观看](https://www.youtube.com/watch?v=sbkeEwhWIks)</i><i>。</i>
---

## 注释

<sup>1</sup>Nicholas Carlini 等，「LLMs unlock new paths to monetizing exploits」，arXiv 预印本 [arXiv:2505.11449v1](https://arxiv.org/html/2505.11449v1)（2025 年 5 月 16 日）。
---

## 致谢

感谢 Palisade Research 的 Artem Petrov 与 Dmitrii Volkov 提供 HackTheBox AI vs Human CTF Challenge 的数据。也感谢 WR CCDC 的组织方、Airbnb CTF 团队、Plaid Parliament of Pwning 以及 DEF CON 资格赛 CTF 的组织方。
