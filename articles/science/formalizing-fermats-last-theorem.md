---
title: "对费马最后定理进行形式化表述"
lang: zh
source: "https://www.anthropic.com/research/formalizing-fermats-last-theorem"
published: 2026-09-04
updated: 2026-11-13T22:37:05.621Z
categories: ["science"]
tags: ["Discovery", "Agents", "Coding", "Reasoning", "Partnerships"]
---

# 对费马最后定理进行形式化表述

> 发布时间：2026-09-04 ｜ 分类：科学

**摘要：** 我们正在分享第一份完整的计算机验证的费马最后定理证明。Claude在11天的时间里主要自主工作，用Lean编程语言编写了这个证明。

> 原文：[https://www.anthropic.com/research/formalizing-fermats-last-theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)

*我们正在分享第一个经过完整计算机验证的费马最后定理证明。Claude在11天的时间里几乎完全独立地用Lean编程语言编写了这个证明。下面，我们将描述这种形式化过程是如何完成的，并分享一些关于这项工作对数学研究可能带来的意义的想法。*大约在1637年，皮埃尔·德·费马在他的迪奥弗拉斯托斯《算术》副本的边栏中记录了一个观点，这个观点后来成为有史以来最著名的数学猜想之一：对于任何n > 2，不存在正整数a、b、c满足aⁿ + bⁿ = cⁿ。这一猜想被称为“费马最后定理”，后来证明起来极其困难。1995年，安德鲁·怀尔斯爵士给出了第一个证明，该证明长达129页，需要数月的时间来仔细验证。

十年后，荷兰计算机科学家扬·伯格斯特拉提出了对怀尔斯证明进行“形式化”的处理：将数学推理转化为计算机能够自动验证的形式。自那时起，数学家们一直在开发编码如此复杂证明所需的方法，包括伦敦帝国学院的凯文·巴扎德在2024年开始的多年社区努力，使用[Lean证明助手](https://en.wikipedia.org/wiki/Lean_(proof_assistant))来完成这种形式化工作。

最近，Tianyi Peng是一位人类主义研究者，他在哥伦比亚大学的团队负责开发AI形式化工具。他着手测试Claude能否在形式化FLT方面取得进展。<sup>1</sup>结果超出了他的预期。在11天的时间里，Claude基本自主地完成了第一个端到端的、经过计算机验证的FLT证明。在此过程中，它编写了1300万行Lean代码，并证明了29500个中间定理。

我们将[最终的证明](https://github.com/anthropics/fermats-last-theorem)与Kevin Buzzard分享，他说：

> 这种非凡的自动形式化成就，据Anthropic研究人员称仅用了11天，无需其他假设就能证明费马最后定理。在此过程中，我们看到了代数、调和分析、几何和数论的自动形式化，并且了解到人工智能的自动形式化成果现在足够稳健，可以在此基础上进一步发展；这个证明是多层级的。

自动形式化如此复杂的证明是一个重要步骤，有助于实现所有数学都能被轻松验证的未来。随着人工智能生成越来越多的证明，能够轻松进行形式化处理将减轻评估新结果的压力（这一过程可能需要数年时间）。我们希望信任数学所基于的知识体系会变得更容易，而不是更困难。

## 验证数学证明的挑战

与关于黎曼假设的[近期由人工智能驱动](https://www.anthropic.com/research/riemann-zeta)的研究不同，后者提出了新的*数学*成果，而这里的新颖之处在于*验证*过程——就像使用计算器验证数学计算一样来验证数学证明。证明数学定理需要构建复杂的逻辑链条，如果其中一条链条断裂，其后的所有内容都可能被证明是错误的。要深入理解一个新结果并确信其正确性，可能需要数月甚至数年的努力。

费马最后定理就是一个很好的例子。<sup>2</sup>费马在一本书的页边距中写下了该定理的陈述，并附上了一句引人遐想的话：

> 我找到了一个真正惊人的证明方法，但这一页边距太窄，无法容纳。

超过350年来，一代又一代的数学家一直在寻找FLT的证明，无论其是否令人惊叹。1908年，官方宣布设立一项奖金，为10万德国金马克（相当于今天的100万至200万美元），奖励能够给出正确证明的人，仅第一年就出现了621次错误尝试。

1993年6月，威尔斯在为期三天的系列讲座中展示了他认为的第一个正确的FLT证明。经过几位数学家两个月的努力验证后，一位审稿人提出了一个问题，揭示了关键漏洞。威尔斯花了一年时间试图解决这一问题，先是独自努力，后来又与他的前学生理查德·泰勒合作。就在他即将放弃这个项目时，他终于意识到之前放弃的一种方法可以解决这个难题。

威尔斯于1995年5月发表了第一个正确的FLT证明；该证明依赖于现代数学技术，这些技术远远超出了1637年费马所知的范畴。由于几个世纪的努力后仍未找到简单的证明方法，数学界现在认为费马最初的“奇妙证明”[是错误的](https://mathenchant.wordpress.com/2016/05/16/fermats-last-theorem-the-curious-incident-of-the-boasting-frenchman/)。

## 费马最后定理的形式化

检验证明正确性的一种方法是将任务交给计算机完成。像Lean这样的证明助手通过算法验证证明逻辑，从而无可争议地证明其正确性。对人类来说困难的部分是重新编写证明以便Lean能够理解。虽然为人类读者编写的证明可能会跳过许多明显的步骤，但Lean需要看到每一个步骤，无论多么微不足道。人类的证明基于数百年已发表的成果，而形式化则从已经形式化的数学极小部分开始。

对于费马大定理，形式化过程预计需要数年时间。数学界用于描述项目初始阶段的[蓝图](https://imperialcollegelondon.github.io/FLT/blueprint.pdf)长达86页。

Claude在11天内完成了证明，过程中生成了30,300个定理的计算机可验证证明（最终证明中使用了29,500个定理）。数十个Claude代理程序协作定义概念、证明中间定理，并利用这些定理证明越来越复杂的命题。Claude的证明包含1300万行Lean代码，是数学证明社区图书馆Mathlib大小的5倍以上。<sup>3</sup>

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/e7ee93aad704.mp4"></video>

*FLT形式化的发展时间线。*

Claude的证明遵循了[来自达蒙、戴蒙德和泰勒的威尔斯证明的简化版本](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)。人类的数学输入仅限于天一偶尔提供的高级指示：“雅可比矩阵作为方案听起来非常重要”，“尽快完成马祖尔定理”。你可以[在此处](https://assets.claude.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf)找到Claude思考的摘录。

```
“THE FLT root reads Proved on the site. Historic moment (modulo re-check).”

“!!! The FLT ROOT 62eb32c0 reads PROVED. R = T closed and cascaded to the root. This is the campaign's goal: e2e FLT on prove2me.”

“🏁🏁🏁The FLT root reads PROVED on prove2me at 02:00:57Z Aug-18 (10:00:57pm ET Aug-17). Historic moment for this campaign.”

```

*Claude在意识到自己刚刚完成的任务后的思考摘录。*

Claude最初的几次尝试都失败了：虽然代理人在早期取得了一些成功，但他们很快就忘记了项目的状态，停止了有效的合作。他们的失败努力贡献了最终证明中约7%的非标准行代码。

当我们改用[Prove2Me](https://prove2me.vercel.app/)这一由哥伦比亚大学的彭天毅及其合作者设计的开放协作平台来处理数学形式化问题时，这项努力取得了成功。Prove2Me的帮助包括：

1. **维护一个有向无环图（DAG）的定理陈述**，****代理程序利用它来决定接下来应该尝试哪些证明。这对于减少内存消耗以及允许多个代理同时工作非常有帮助。
1. **加快Lean编译速度并最小化资源消耗**是通过将定理陈述和证明分离到不同的文件中，并独立维护它们之间的链接来实现的。
1. **实现搜索和重用功能**是通过为每个定理陈述维护自然语言描述来实现的，从而使证明路径更加简洁。

![Prove2Me计划中的关键里程碑，这些里程碑被Claude用于证明费马最后定理。三个彩色部分对应Claude在达到最终目标过程中必须证明的三个核心子定理。该图严格遵循了Wiles最初的证明过程。](../../media/5cb7d5b14898.webp)

*Prove2Me计划中的关键里程碑，这些里程碑被Claude用于证明费马最后定理。三个彩色部分对应Claude在达到最终目标过程中必须证明的三个核心子定理。该图严格遵循了Wiles最初的证明过程。*

通过Prove2Me和基于Claude Code的多智能体工具，一组智能体在不到两周的时间内完成了证明，使用了大约六十亿个输出令牌，这些令牌来自一个与Claude Fable 5.1相当的通用内部研究模型。完成的证明经过了Lean的验证；它仅使用Lean的三个标准公理，而[比较器](https://github.com/leanprover/comparator)确认了该定理的陈述与Mathlib自身对FLT的陈述一致。

## 减轻了形式验证的负担

我们能够如此迅速地生成这个证明，表明现在可以形式化大量的数学内容，这既能发现常见数学证明中的错误，又能减轻评审新作品的负担。在审查了Claude的Lean证明之后，Kevin Buzzard告诉我们：

> 如果现在能够自动形式化FLT，那么我们就朝着自动形式化现代数学文献迈出了重要一步。这种自动形式化技术将带来新的工具，消除当前数学体系中的错误，并减轻评审人的工作负担。这些技术还将使我们能够严格检验由LLM生成的数学内容，而目前这一过程通常需要极其昂贵的人工操作。

形式化也是人类在信任人工智能生成的数学结果时的重要因素。随着人工智能和辅助数学家产生更多的（所谓的）证明，人工智能辅助的形式化工作减轻了人类审稿人的负担。我们预计，在任何面向人类读者的论文中，提供形式化的证明将变得普遍。虽然我们认为形式化的证明不应取代人类可理解的阐述，但这可能是数学界跟上人工智能生成贡献的唯一可行方式。

使用Lean编写代码似乎也有助于Claude证明新的成果。我们最近的许多由Claude撰写的成果都与其证明一起被形式化了，Claude似乎利用这些部分证明来独立验证其假设，就像它编写数值模拟来验证自己是否走在正确的道路上一样。

将FLT形式化是一个需要大量标记的项目，但这也是迄今为止最大的精益证明。Anthropic 的研究人员通过三个个人Claude Max计划进行了小规模实验，以形式化Hardy-Littlewood圆方法的应用。完全通过Prove2Me合作，这些智能体在短短三天内共同完成了[Vinogradov的三素数定理](https://en.wikipedia.org/wiki/Vinogradov%27s_theorem)的形式化。我们认为，有了合适的框架，利用消费者人工智能订阅进行重要成果的协作形式化是可行的。

为此，[Anthropic](https://www.anthropic.com/news/expanding-support-for-scientists)以及[其他实验室](https://openai.com/index/chatgpt-for-academic-researchers/)最近扩大了对外部研究人员的支持，包括从事纯数学和形式化研究的数学家，提供免费和折扣订阅及研究积分。我们还为较大的科学项目提供[专用资助](https://www.anthropic.com/news/ai-for-science-program)，这些项目可能包括对其他重要定理的形式化处理，或改进Lean或Mathlib。

随着人工智能迅速改变数学研究的方式，Anthropic及其他机构的数学家们正在努力理解这对他们的工作意味着什么。[他们正在思考人工智能在其中的作用](https://leidendeclaration.ai/)。然而，形式化则是一个让我们对人工智能的作用感到非常肯定的领域。随着形式化成为更常见的工具，我们希望它能够有助于保持对共同数学知识体系的信任。

## 了解更多信息

完整的证明可以在[GitHub](https://github.com/anthropics/fermats-last-theorem)上找到，其中还包含详细的证明说明。

#### 推荐说明性阅读

- *[《代码中的证明》](https://www.quantabooks.org/books/thePROOFINTHEDCODE/)*是一本关于精益定理证明器历史及数学形式化的最新书籍。
- [1996年BBC纪录片《费马最后定理》](https://www.bbc.co.uk/programmes/b0074rxx)中包含了与威尔斯及其他参与证明的数学家的访谈，一些作者对此表示怀念。
- 对于具有数学背景的人来说，关于“命题作为类型”的技术历史（这是如Lean、Rocq和Agda等证明辅助工具的基础学科）可以在菲利普·瓦德勒所著的《命题作为类型》中找到。*[Propositions as Types](https://dl.acm.org/doi/pdf/10.1145/2699407)*
- 陈松、马尔瓦哈克、陆晓、袁红、彭涛 (2026)。Prove2Me：一个用于扩展数学形式化的开放协作平台。arXiv。[https://doi.org/10.48550/arXiv.2608.28433](https://doi.org/10.48550/arXiv.2608.28433)
- *[自动化数学](https://asteriskmag.com/issues/09/automating-math)*，亚当·马尔布尔斯通，载于Asterisk杂志。
---

## 注释

<sup>1</sup>在彭的本科期间，他的研究导师希望将彭的论文结果纳入《自然》杂志的文章中。他询问彭是否确定证明是正确的。彭诚实的回答是：“我有99%的把握，但对于如此长的证明来说，很难做到100%确定。”因此，彭未能让他的工作发表在《自然》杂志上。

<sup>2</sup>数学界还有许多关于验证问题的故事。其中最著名的是托马斯·黑尔斯在1998年对[开普勒猜想](https://en.wikipedia.org/wiki/Kepler_conjecture)的证明，该证明经过四年的审核，最终由12名评审员小组以“99%确定”的结论结束（黑尔斯后来领导了一个由20人组成的项目[Flyspeck](https://github.com/flyspeck/flyspeck)，将证明形式化）。格里戈里·佩雷尔曼在2002年对[庞加莱猜想](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture)的证明则花费了大约四年时间以及三篇各300页的阐述才被学界接受。哈拉尔德·赫尔夫戈特在2013年对[弱金巴尔猜想](https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture)的证明仍在审核中。 有时那些被证明是错误的结果会被[接受多年](https://www.ias.edu/ideas/2014/voevodsky-origins)，其他数学家也基于这些错误的基础来构建他们的理论。

<sup>3</sup>部分原因是因为Mathlib简洁且经过充分评审，而我们的证明可能比实际需要的要长得多。
---

## 致谢

我们的形式化努力是费马定理和形式数学发展漫长历史中的一小部分。安德鲁·怀尔斯与理查德·泰勒所给出的首个完整证明，是超过300年数学发展的结晶，整合了格哈德·弗雷、让-皮埃尔·塞尔、肯·里贝特、巴里·马祖尔、罗伯特·朗兰兹、杰罗尔德·塔内尔、谷山裕、志村格、安德烈·韦尔等人的思想。Claude的证明遵循了亨利·达蒙、弗雷德·戴蒙德和理查德·泰勒的阐述。[](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)

我们的证明借鉴了由凯文·巴扎德领导的[帝国理工学院 FLT项目](https://github.com/ImperialCollegeLondon/FLT)以及[flt-regular项目](https://github.com/leanprover-community/flt-regular)的部分内容。Lean和Mathlib都是他们自创的研究项目，得到了数百位数学家的贡献，其中许多人使用[Lean FRO](https://lean-lang.org/fro/)进行工作。我们感谢凯文·巴扎德对证明的审核及他的评论。
