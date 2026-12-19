---
title: "形式化费马大定理"
lang: zh
source: "https://www.anthropic.com/research/formalizing-fermats-last-theorem"
published: 2026-09-04
updated: 2026-11-13T22:37:05.621Z
categories: ["science"]
tags: ["Discovery", "Agents", "Coding", "Reasoning", "Partnerships"]
---

# 形式化费马大定理

> 发布时间：2026-09-04 ｜ 分类：科学

**摘要：** 我们在此分享首个完整的、经计算机检验的费马大定理证明。Claude 在 11 天里基本自主地用 Lean 编程语言写下了这份证明。

> 原文：[https://www.anthropic.com/research/formalizing-fermats-last-theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)

<i>我们在此分享首个完整的、经计算机检验的费马大定理证明。Claude 在 11 天里基本自主地用 Lean 编程语言写下了这份证明。下文将介绍形式化是如何完成的，并谈谈这项工作对研究数学可能意味着什么。

</i>约 1637 年，皮埃尔·德·费马在他那本丢番图《算术》的页边随手写下一个论断，日后成为史上最著名的数学猜想之一：对任意 n > 2，不存在正整数 a、b、c 满足 aⁿ + bⁿ = cⁿ。后世称为[费马大定理](https://www.youtube.com/watch?v=1BSFyEIY2BY)（FLT）的这个猜想，证明起来异常困难。第一个证明出自安德鲁·怀尔斯爵士，发表于<i> </i>1995 年，长达 129 页，需要数月细致工作才能核验。

十年后，荷兰计算机科学家 Jan Bergstra 提出把怀尔斯的证明「形式化」：把数学推理转成计算机能自动检验的形式。此后，数学家一直在开发编码如此复杂证明所需的方法，其中包括 2024 年由伦敦帝国理工学院的 Kevin Buzzard 发起、使用 [Lean 证明助手](https://en.wikipedia.org/wiki/Lean_(proof_assistant))[完成形式化](https://lean-lang.org/use-cases/flt/)的多年社群协作。

最近，Anthropic 研究员 Tianyi Peng——他在哥伦比亚大学的小组专门构建 AI 形式化工具——着手测试 Claude 能否在 FLT 形式化上取得进展。<sup>1</sup>结果超出他的预期。11 天内，Claude 基本自主地给出了首个端到端、经计算机检验的 FLT 证明。过程中它写下 1300 万行 Lean 代码，证明了 29,500 条中间定理。

我们把[得到的证明](https://github.com/anthropics/fermats-last-theorem)拿给 Kevin Buzzard 看，他说：

> 这项非凡的自动形式化成就，据 Anthropic 研究者说只用了 11 天，就在除数学公理外不作任何假设的前提下证明了费马大定理。一路上我们看到了代数、调和分析、几何与数论的自动形式化，也由此得知 AI 自动形式化的产物如今已稳健到可以在其上继续搭建；这份证明是分层的。

自动形式化像 FLT 这样复杂的证明，是朝「所有数学都能被便捷检验」的未来迈出的重要一步。随着 AI 产出越来越多证明，轻松形式化成果的能力可以减轻评估新结果的负担（这个过程可能耗上年头）。我们希望，数学所依托的知识体系会变得更容易、而不是更难被信任。

## 核验数学证明的难题

与[近期 AI 驱动](https://www.anthropic.com/research/riemann-zeta)的黎曼猜想工作不同——那项工作产出了新颖的<i>数学</i>——这里新颖的是<i>核验</i>：像用计算器检查数学计算那样检查一份数学证明。证明数学定理需要组装复杂的逻辑链条，只要有一环断裂，其后的一切都可能不成立。要把一项新结果理解到足以确信其正确，往往要花数月甚至数年的功夫。

费马大定理就是个很有说明力的例子。<sup>2</sup>费马在书页边写下定理陈述，还附了一句撩人的话：

> 我已发现一个真正美妙的证明，可惜这页边太窄，写不下。

此后 350 多年，一代代数学家寻找 FLT 的证明，美妙与否都已不重要。1908 年，有人悬赏 10 万德国金马克（约合今天的 100 万至 200 万美元）征集正确证明，仅头一年就收到 621 份<i>错误</i>的尝试。

1993 年 6 月，怀尔斯用连续三天的讲座公布了他认为第一个正确的 FLT 证明。在几位数学家紧锣密鼓核验两个月后，一位评审向怀尔斯提了个问题，暴露出一处关键漏洞。怀尔斯花了一年试图补上，先独自攻关，后来与前学生 Richard Taylor 合作。就在快要放弃时，他终于意识到早先被自己舍弃的一条思路可以修复证明。

1995 年 5 月，怀尔斯发表了 FLT 的第一个正确证明；它依赖的现代数学技巧，远远超出 1637 年的费马所能知晓。经过数百年的寻找仍无初等证明，数学界如今认为费马本人那个「美妙证明」[并不正确](https://mathenchant.wordpress.com/2016/05/16/fermats-last-theorem-the-curious-incident-of-the-boasting-frenchman/)。

## 形式化费马大定理

检验证明正确性的一个办法，是让计算机来做。像 Lean 这样的证明助手用算法验证证明的逻辑，毫无疑问地表明其正确。对人类而言难的部分，是改写证明让 Lean 能读懂。写给人看的证明会跳过许多显而易见的步骤，Lean 却要求看到每一步，无论多琐碎。人类证明还建立在数百年的发表成果之上，而形式化只能从已被形式化的那一小部分数学出发。

对 FLT 而言，形式化过程原本预计要花上好几年。光是数学社群用来描述项目初始阶段的[蓝图](https://imperialcollegelondon.github.io/FLT/blueprint.pdf)就有 86 页。

Claude 用 11 天完成了证明，一路上给出 30,300 条定理的计算机可验证证明（最终证明用上其中 29,500 条）。数十个 Claude 智能体协作定义概念、证明中间定理，再用这些定理去证明越来越难的命题。Claude 的证明有 1300 万行 Lean 代码，是该定理所依托的主要社群数学证明库 Mathlib 的 5 倍多。<sup>3</sup>

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/e7ee93aad704.mp4"></video>

<em>FLT 形式化的时间推进。</em>

Claude 的证明沿用了[ Darmon、Diamond 与 Taylor 对怀尔斯证明的简化版本](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)。来自人类的数学输入，仅限于 Tianyi 偶尔给出的高层指令：「把 Jacobian 当作概形听起来优先级很高」「尽快把 Mazur 定理做掉」。Claude 思考过程的节录可在[这里](https://assets.claude.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf)找到。

```
“THE FLT root reads Proved on the site. Historic moment (modulo re-check).”

“!!! The FLT ROOT 62eb32c0 reads PROVED. R = T closed and cascaded to the root. This is the campaign's goal: e2e FLT on prove2me.”

“🏁🏁🏁The FLT root reads PROVED on prove2me at 02:00:57Z Aug-18 (10:00:57pm ET Aug-17). Historic moment for this campaign.”

```

<em>Claude 意识到自己刚刚完成了什么时的思考节录。</em>

Claude 最初有若干次尝试失败了：智能体虽有些早期进展，却很快弄丢项目状态，无法有效协作。这些失败的努力贡献了最终证明中约 7% 的非样板代码行。

转机出现在我们改用 [Prove2Me](https://prove2me.vercel.app/) 之后——这是由 Tianyi Peng 与他在哥伦比亚大学的合作者设计的、用于数学形式化的开放协作平台。Prove2Me 的帮助体现在：

1. <b>维护一张由定理陈述构成的有向无环图（DAG）</b>，智能体据此<b> </b>决定接下来该尝试哪些证明。这对缓解记忆退化、让多个智能体并行工作尤其有用。
1. <b>加快 Lean 编译并降低资源消耗</b>：把定理陈述与证明分放到不同文件，二者之间的关联独立维护。
1. <b>支持检索与复用</b>：为每条定理陈述保留自然语言描述，从而得到更简洁的证明路径。

![Claude 用于形式化费马大定理的 Prove2Me 计划中的关键里程碑。三个彩色区块对应 Claude 在通往最终目标途中必须证明的三条核心子定理。这张图与怀尔斯的原始证明高度吻合。](../../media/5cb7d5b14898.webp)

<em>Claude 用于形式化费马大定理的 Prove2Me 计划中的关键里程碑。三个彩色区块对应 Claude 在通往最终目标途中必须证明的三条核心子定理。这张图与怀尔斯的原始证明高度吻合。</em>

借助 Prove2Me 与基于 Claude Code 的多智能体脚手架，一队智能体在不到两周内完成了证明，消耗了一个通用内部研究模型（大致相当于 Claude Fable 5.1）约 60 亿输出令牌。成品证明由 Lean 检验，只用到 Lean 的三条标准公理；另有[比对工具](https://github.com/leanprover/comparator)确认该定理的陈述与 Mathlib 自己的 FLT 陈述一致。

## 减轻形式化验证的负担

我们能以这样的速度产出证明，说明大范围形式化数学如今已可行，这既可能查出共有数学证明体系中的错误，也能减轻评审新成果的负担。审阅 Claude 的 Lean 证明后，Kevin Buzzard 告诉我们：

> 如果现在就能自动形式化 FLT，那我们朝自动形式化现代数学文献迈出了一大步。这类自动形式化技术会催生新工具，清除当前数学语料中的错误，并减轻评审人的负担。这些技术还能让我们严格检验 LLM 生成的数学——目前这通常是极昂贵、由人类主导的过程。

形式化也是人类对 AI 生成的数学结果建立信心的重要因素。随着 AI 与 AI 辅助的数学家产出的（声称的）证明比以往任何时候都多，AI 辅助的形式化替人类评审者分担了一部分负荷。我们预计，今后为面向人类读者的任何论述附上一份形式化证明会成为常态。尽管我们认为形式化证明不应取代人类可理解的阐释，但它可能是数学界跟上 AI 产出贡献的唯一可行途径。

写 Lean 似乎也帮助 Claude 证明新结果。我们近期不少由 Claude 撰写的结果，都是在证明的同时并行做了形式化；Claude 看起来会用这些部分证明来独立检验自己的假设，很像它写数值模拟来确认方向没错。

形式化 FLT 是个极耗令牌的项目，但它也是有史以来最大的 Lean 证明。Anthropic 研究者用三个个人 Claude Max 订阅做了个小实验，形式化 Hardy-Littlewood 圆法的应用。这些智能体完全通过 Prove2Me 协作，仅用三天就共同完成了[维诺格拉多夫三素数定理](https://en.wikipedia.org/wiki/Vinogradov%27s_theorem)的形式化。我们认为，只要脚手架合适，用消费级 AI 订阅协作形式化重大成果是可实现的。

为此，[Anthropic](https://www.anthropic.com/news/expanding-support-for-scientists)以及[其他实验室](https://openai.com/index/chatgpt-for-academic-researchers/)近来都扩大了对外部研究者的支持——包括从事纯数学与形式化的数学家——提供免费或折扣订阅与研究额度。我们还为较大的科学项目提供[专项资助](https://www.anthropic.com/news/ai-for-science-program)，其中就可能包括形式化其他重大定理，或改进 Lean 与 Mathlib。

随着 AI 迅速改变做数学研究的样子，Anthropic 内外的数学家[都在努力消化这对自身工作意味着什么](https://leidendeclaration.ai/)。不过在形式化这件事上，我们对 AI 的角色毫无疑问地持乐观态度。随着形式化成为更日常的工具，我们希望它有助于维系人们对共有数学知识体系的信任。

## 了解更多

完整证明及一份书面解读可在 [GitHub](https://github.com/anthropics/fermats-last-theorem) 上获取。

#### 推荐的科普读物

- <i>[《代码中的证明》](https://www.quantabooks.org/books/the-proof-in-the-code/)</i>是近期一本讲述 Lean 定理证明器与数学形式化历史的书。
- [1996 年 BBC 纪录片《费马大定理》](https://www.bbc.co.uk/programmes/b0074rxx)采访了怀尔斯及参与证明的其他数学家，本文几位作者对其怀有亲切的回忆。
- 有数学背景的读者，可在 Philip Wadler 的<i>[《命题即类型》](https://dl.acm.org/doi/pdf/10.1145/2699407)</i>中读到「命题即类型」（Lean、Rocq、Agda 等证明助手的底层学科）的技术史。
- Chen, S., Marwaha, K., Lu, X., Yuen, H., &amp; Peng, T. (2026). Prove2Me：面向规模化数学形式化的开放协作平台。arXiv. [https://doi.org/10.48550/arXiv.2608.28433](https://doi.org/10.48550/arXiv.2608.28433)
- <i>[《自动化数学》](https://asteriskmag.com/issues/09/automating-math)</i>，Adam Marblestone，载于 Asterisk Magazine。
---

## 注释

<sup>1</sup>Peng 本科时，他的研究导师想把其毕业论文中的结果写进一篇 <i>Nature</i> 文章，问他是否确定证明正确。Peng 诚恳地回答：「我 99% 确定，但这么长的证明很难 100% 有把握。」他的工作因此没能在 <i>Nature</i> 发表。

<sup>2</sup>数学界在核验上挣扎的故事还有很多。最著名的之一是 Thomas Hales 1998 年对[开普勒猜想](https://en.wikipedia.org/wiki/Kepler_conjecture)的证明，它审了四年，最后由 12 人评审小组以「99% 确定」收场（Hales 后来带了一个 20 人项目 [Flyspeck](https://github.com/flyspeck/flyspeck) 把证明形式化）。Grigori Perelman 2002 年对[庞加莱猜想](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture)的证明，让学界花了约四年、三份 300 页的阐释才接受。Harald Helfgott 2013 年对[弱哥德巴赫猜想](https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture)的证明至今仍在评审中。有时被证明是错的结果会[被接受多年](https://www.ias.edu/ideas/2014/voevodsky-origins)，其他数学家还在这些错误地基上建起自己的理论。

<sup>3</sup>这部分是因为 Mathlib 简洁且经过充分审阅，而我们的证明很可能比实际需要的长得多。
---

## 致谢

我们的形式化努力，只是费马定理与形式数学漫长历史中的一小片。Andrew Wiles 与 Richard Taylor 的第一个完整证明，是 300 多年数学的集大成，融合了 Gerhard Frey、Jean-Pierre Serre、Ken Ribet、Barry Mazur、Robert Langlands、Jerrold Tunnell、谷山丰、志村五郎和 André Weil 等人的思想。Claude 的证明沿用了 [Henri Darmon、Fred Diamond 与 Richard Taylor 的阐释。](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)

我们的证明改编了 Kevin Buzzard 领衔的[帝国理工 FLT 项目](https://github.com/ImperialCollegeLondon/FLT)与[flt-regular 项目](https://github.com/leanprover-community/flt-regular)的部分成果。Lean 与 Mathlib 本身都是心血之作，汇聚了数百位数学家的贡献，其中许多人与 [Lean FRO](https://lean-lang.org/fro/) 合作。我们感谢 Kevin Buzzard 审阅证明并给出意见。
