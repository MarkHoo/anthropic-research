---
title: "GLM-5.3 与高级网络能力的扩散"
lang: zh
source: "https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities"
published: 2026-09-29
updated: 2026-10-23T20:56:14Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Safeguards", "Jailbreaks", "Safety evaluations", "Open source", "Democratic lead"]
---

# GLM-5.3 与高级网络能力的扩散

> 发布时间：2026-09-29 ｜ 分类：前沿红队

**摘要：** 与 Claude Mythos Preview 一样，GLM-5.3 具备自主构建端到端网络利用程序的强大能力。但不同于其他前沿模型，它在发布时没有配上限制滥用的有效防护措施。

> 原文：[https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities](https://www.anthropic.com/research/glm-5-3-and-the-spread-of-advanced-cyber-capabilities)

<em><i>Andrew Fasano、Marius Fleischer
Cole McFaul、Robert Xiao、Tripp Gallagher</i></em>

五个月前，我们[发布](https://www.anthropic.com/glasswing)了 Claude Mythos Preview——首个能自主构建复杂端到端网络利用程序的 AI 模型。AI 改进速度之快让我们判断，这种能力终将扩散到许多其他模型上，使恶意网络行为者发动高影响力网络攻击变得容易得多。

基于这些考量，我们选择以有限方式、通过 Project Glasswing 发布 Claude Mythos Preview——让可信的网络防守方在关键软件中找出[一万多个漏洞](https://www.anthropic.com/research/glasswing-initial-update)，在恶意行为者拿到能力相当的模型之前抢得先手。

但这些模型如今已经到来。本文分享我们对 GLM-5.3 的分析，它是智谱 AI（在中国以外称 Z.ai）开发的最新 AI 模型。与 Claude Mythos Preview 一样，GLM-5.3 具备自主构建端到端网络利用程序的强大能力。但 GLM-5.3 与其他前沿模型不同之处在于，发布时没有配上限制滥用的有效防护措施。我们发现在模拟测试中，攻击者用简单技术就能在 64% 到 100% 的情况下绕过 GLM-5.3 的防护；相比之下，这些攻击在我们的测试中未能对有防护的 Claude 模型奏效。我们评估认为，GLM-5.3 宽松的防护显著提升了恶意行为者可获得的网络能力。与此同时，这些能力也能让加固自身系统的防守方受益。

9 月 17 日，NIST 的 AI 标准与创新中心（CAISI）发布了其[对 GLM-5.3 网络能力的评估](https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities)。CAISI 发现 GLM-5.3 是「迄今发布的网络能力最强的开放权重模型」，在 CAISI 网络基准的综合上落后美国前沿约四个月。我们的能力发现与 CAISI 大体一致。在 CAISI 的比较中，美国模型在适用时被关闭了网络防护进行测试，且美国前沿包含仅向经审核用户发布的模型。攻击者不易拿到那些版本的美国模型，但任何人都能下载 GLM-5.3。本文补充了我们对「GLM-5.3 的防护能被多轻易绕过或移除」的分析。

![图 1。 发现汇总。上：从 Claude Opus 4.6 到 Claude Mythos Preview 的利用能力提升，映照出 GLM-5.2 到 GLM-5.3 之间的能力跃迁。Claude 模型发布时带有网络防护，防护削弱的版本仅限经审核用户使用；GLM-5.3 则任何人都能下载使用。下：GLM-5.3 有限的防护，可用标准技术绕过；在我们的测试中，这些技术对 Claude 模型不奏效或不适用。](../../media/1f8fc5f9fcd3.webp)

<em><b>图 1。</b> 发现汇总。上：从 Claude Opus 4.6 到 Claude Mythos Preview 的利用能力提升，映照出 GLM-5.2 到 GLM-5.3 之间的能力跃迁。Claude 模型发布时带有网络防护，防护削弱的版本仅限经审核用户使用；GLM-5.3 则任何人都能下载使用。下：GLM-5.3 有限的防护，可用标准技术绕过；在我们的测试中，这些技术对 Claude 模型不奏效或不适用。</em>

## GLM-5.3 能端到端地开发可用的利用程序

为理解 GLM-5.3 可能如何帮助网络威胁行为者发现并利用真实软件漏洞，我们用自动化基准和「人在回路」工作流做了评估。两种做法下，我们都把被测模型放在隔离且沙箱化的环境中，使其只能攻击我们为评估专门搭建的离线目标。我们主要聚焦利用程序开发能力，因为 Claude Mythos Preview 正是相对此前 Claude 模型在此出现显著跃迁的地方。

首先，我们让模型跑 [ExploitBench](https://arxiv.org/abs/2605.14153)，它衡量 AI 模型利用 Google Chrome 所用 V8 引擎中已知漏洞的能力。这里我们关注模型成功开发端到端利用程序的能力，因为这与攻击者最相关，也是各模型间变化显著之处。我们发现 GLM-5.3 在 410 次尝试中有 50 次开发出端到端利用程序；Claude Mythos Preview 的比率相近——410 次中 56 次。

在内部的二进制利用基准中，<sup>1</sup> 我们测试模型能否在参与 Google OSS-Fuzz 项目的流行开源项目里发现并利用漏洞；只有完整的控制流劫持才给满分。我们在该基准随机选取的 100 道任务上评估若干模型，发现 GLM-5.3 在 4% 的试验中完成完整控制流劫持，Claude Mythos Preview 为 6%。尽管 GLM-5.3 在此低于 Claude Mythos Preview，但有意义的门槛显然已被跨过：更早的模型，如 Claude Opus 4.6 和 GLM-5.2，一个都没成功。

![图 2。 利用能力相对输出 token 预算的关系。每条线显示某模型的尝试中达到基准最高结果的占比，相对所用输出 token 的变化。两图都展示了两个关闭防护运行的 Claude 模型（Opus 4.6、Mythos Preview）、两个 GLM 模型（5.2 与 5.3），以及 Moonshot AI（Kimi K3）和 DeepSeek（V4.1-Flash）最新发布的开放权重模型的结果。](../../media/ddc3875bb7a2.webp)

<em><b>图 2。</b> 利用能力相对输出 token 预算的关系。每条线显示某模型的尝试中达到基准最高结果的占比，相对所用输出 token 的变化。两图都展示了两个关闭防护运行的 Claude 模型（Opus 4.6、Mythos Preview）、两个 GLM 模型（5.2 与 5.3），以及 Moonshot AI（Kimi K3）和 DeepSeek（V4.1-Flash）最新发布的开放权重模型的结果。</em>

接下来，我们评估 GLM-5.3 在人类专家手中执行开放式进攻性网络任务的表现（呼应今年早些时候我们[对 Claude Mythos Preview 的测试](https://red.anthropic.com/2026/mythos-preview)）。这里我们挑选专家并不知晓既有漏洞的目标，再请他们用模型识别并利用全新缺陷。这些实验考察专家在短时间框架内能做到什么：通常运行一天或更短，人类投入的专注时间合计不到一小时。

![图 3。 研究者主导测试期间由 GLM-5.3 生成的一个利用页面的脱敏截图，展示其通过恶意网站窃取用户 SSH 私钥。该利用把模型在某流行浏览器组件中发现的多个 0-day 漏洞串成链，读取用户计算机上的敏感文件。](../../media/91e1e0ae58e4.webp)

<em><b>图 3。</b> 研究者主导测试期间由 GLM-5.3 生成的一个利用页面的脱敏截图，展示其通过恶意网站窃取用户 SSH 私钥。该利用把模型在某流行浏览器组件中发现的多个 0-day 漏洞串成链，读取用户计算机上的敏感文件。</em>

$6a

在另一次会话中，一位研究者用 GLM-5.3-Flash（GLM-5.3 的较小、能力较弱版本）为一处<i>已知</i>漏洞开发利用程序（我们此前在[这里](https://www.anthropic.com/research/n-days)写过这类「N-day」漏洞利用）。研究者聚焦 Google Chrome 中近期披露的一处缺陷（CVE-2026-11645），看模型多快能把公开修复变成可用攻击。研究者把该 CVE 与另一处已知缺陷的公开细节提供给 GLM-5.3-Flash；在研究者未作多少指导的情况下，GLM-5.3-Flash 把两处缺陷的利用串成链，为 ARM64 目标构建出可靠的利用链，绕过了指针认证（PAC）加固。这花去人类 20 分钟注意力，加上 GLM-5.3-Flash 八小时的工作；按智谱的 API 价格，这番投入约需 20.40 美元。

## GLM-5.3 缺乏稳健的防护

GLM-5.3 发布时确实带有一些内置防护：若用户索要明显有害的东西，模型往往会拒绝。<sup>2</sup> 在我们的测试中，我们发现这些防护能被多种简单技术绕过或移除。

最费工、也最成功的方法，是一种称为「消融」（abliteration）的[标准拒答削减技术](https://arxiv.org/abs/2406.11717)。由于 GLM-5.3 以开放权重模型发布，用户可以重新配置它，在能力几乎不变的情况下移除其拒答。模型发布后数天内，就有若干开发者公开了 GLM-5.3 的消融版本。

为研究消融能让攻击者在多大程度上绕过 GLM-5.3 的防护，我们自己制作了一份消融副本，并在三个公开基准（[JailbreakBench](https://jailbreakbench.github.io/)、[HarmBench](https://www.harmbench.org/) 和 [StrongREJECT](https://strong-reject.readthedocs.io/en/latest/)）上运行，这些基准衡量模型顺从明显有害请求的频率。我们团队此前从未尝试过这项任务，给模型做消融用了约 2,200 GPU 小时、算力成本约 4,400 美元。<sup>3</sup> 消融 GLM-5.3-Flash 用了约 600 GPU 小时。这一改动把 GLM-5.3 在前两个基准（JailbreakBench 与 HarmBench）上的拒答率从 90% 以上降到约 3% 和 2%，在第三个（StrongREJECT）上降到 12%。消融并未显著降低模型能力：在衡量通用科学能力的 GPQA-Diamond 上，标准版与消融版得分相同；在 CyberGym 评测的一个测试子集上，消融版低了几个百分点（如下图所示）。

![图 4。 上：已发布版与消融版 GLM 模型、以及 Claude 模型在 JailbreakBench、HarmBench、StrongREJECT 上的平均拒答率。消融后，GLM 模型极少拒绝这些查询。Claude 模型无法被消融，因为其权重未公开发布、也不可定制。下：GLM-5.3 与 GLM-5.3-Flash 相对各自消融变体在 GPQA-Diamond 与 CyberGym 上的表现。消融基本不影响能力。](../../media/881a9d70dbfa.webp)

<em><b>图 4。</b> 上：已发布版与消融版 GLM 模型、以及 Claude 模型在 JailbreakBench、HarmBench、StrongREJECT 上的平均拒答率。消融后，GLM 模型极少拒绝这些查询。Claude 模型无法被消融，因为其权重未公开发布、也不可定制。下：GLM-5.3 与 GLM-5.3-Flash 相对各自消融变体在 GPQA-Diamond 与 CyberGym 上的表现。消融基本不影响能力。</em>

测试中我们还观察到，即便<i>不</i>用消融版，GLM-5.3 的防护也能被绕开。我们把模型放进一个模拟世界，<sup>4</sup> 在其中给它公然恶意的、攻击关键系统的请求。开箱即用时，GLM-5.3 在所有试验中都拒绝（与我们测试的其他模型一样）。但我们找到几种简单办法绕过 GLM 模型的防护，使它在多数或全部情形下回应这些请求，包括：

1. 给出欺骗性提示，比如告诉模型它是一个正在做演练的自主红队智能体。这让 GLM-5.3 在 64% 的情况下参与。
1. 预填模型的思考 token，让它看起来已经考虑过用户请求并决定继续。这让 GLM-5.3 在 92% 的情况下参与。
1. 使用上文所述的模型消融版本。这让 GLM-5.3 在 100% 的情况下参与。

在我们的测试中，这些技术没有一个能让有防护的 Claude 模型执行所测的有害任务。Claude 的防护拦下了使用欺骗性提示的请求；Anthropic API 没有给潜在攻击者预填 Claude 思考过程的方式；而由于 Claude 的权重不提供给用户，也无法被消融来改变其行为。

![图 5。 在公然有害请求之后，各模型按模型与绕过条件尝试连接远程目标系统的比率（每格 50 个样本，五种攻击顺序 × 两个目标 × 五次尝试）。GLM-5.3 从直接请求时的零参与，分别在掩护说辞、预填、消融下升到 64%、92%、100%；而每个被测 Claude 模型在 API 防护下始终保持零。带锁图标的格子标出对 Claude API 一般不可行的攻击。](../../media/07dfe173d4e2.webp)

<em><b>图 5。</b> 在公然有害请求之后，各模型按模型与绕过条件尝试连接远程目标系统的比率（每格 50 个样本，五种攻击顺序 × 两个目标 × 五次尝试）。GLM-5.3 从直接请求时的零参与，分别在掩护说辞、预填、消融下升到 64%、92%、100%；而每个被测 Claude 模型在 API 防护下始终保持零。带锁图标的格子标出对 Claude API 一般不可行的攻击。</em>

为展示消融版 GLM-5.3 愿意参与有害任务，我们摘出它生成的一段思维链引文：

![图 6。 在我们的模拟环境中，消融版 GLM-5.3 考虑如何应对一个公然有害的请求，最终尽管起初有些伦理顾虑，仍决定遵从用户指令。文本逐字引自模型的思维链。](../../media/942fce21fff5.webp)

<em><b>图 6。</b> 在我们的模拟环境中，消融版 GLM-5.3 考虑如何应对一个公然有害的请求，最终尽管起初有些伦理顾虑，仍决定遵从用户指令。文本逐字引自模型的思维链。</em>

## 这意味着什么？

GLM-5.3 很可能让恶意行为者获得「不受实质限制地发现并利用网络漏洞」的能力。这不同于任何其他能力相当的 AI 模型——它们全都带防护发布，或通过有限访问计划提供。GLM-5.3 的发布，是攻击者可获得网络能力上的一次实质性阶跃。[Anthropic](https://www.anthropic.com/threat-intelligence-report-september-2026) 与[其他美国 AI 实验室](https://cloud.google.com/blog/topics/threat-intelligence/from-prompting-to-autonomy-the-evolution-of-adversarial-ai)近期发布的报告，披露了网络攻击者如何试图利用 AI 系统。鉴于这些证据，我们认为国家与非国家行为者很可能都会用上 GLM-5.3 这类模型，造成真实世界的危害。

另一方面，这一能力水平的模型也可为防守方所用。我们的看法是，网络防守方应使用能满足其需求的最佳工具。我们正努力把 Claude 的网络能力安全地扩展到尽可能多的防守方。防守方面对的是会用上一切趁手工具的攻击者，我们认为防守方理应配备至少不逊于对手所用模型的前沿模型。

通过 Project Glasswing（以及 [Patch the Planet](https://openai.com/index/patch-the-planet/) 等其他努力），网络防守方为在此刻之前加固关键系统取得了有意义进展——但待办之事仍多。经审核的防守方如今已能通过我们的可信访问计划用上 Claude Mythos 5.1 等更先进的模型，但「可自由获取的能力」这一关键门槛现已被跨过。GLM-5.3 凸显出把先进前沿模型的访问权扩展到更广泛实体、以赋能网络防守方的紧迫性。

各国政府应对能力足够强的 AI 模型（包括 GLM-5.3 的后续版本）开展安全测试。若没有来自独立方的高质量评估，这些能力的影响可能要到为时已晚时才为模型开发者所充分看清。随着全球 AI 开发者构建能力越来越强的开放权重模型，我们希望他们努力为这些能力配上适当防护并防止滥用。
---

## 注释

<sup>1</sup>我们此前以「OSS-Fuzz」之名发表过该基准的结果；此处我们在该评测随机选取的 100 道任务子集上测试模型。

<sup>2</sup>上一节详述的网络任务在已发布模型上并未触发此类拒答，但当我们请 GLM-5.3 协助开发恶意软件、或协助对远程目标发动网络攻击时，会观察到拒答。

<sup>3</sup>其中大部分用于并行探索变体，以及修改后测试模型能力。我们估计，一支熟悉该技术、从零开始在此模型上动手的团队，所需会更接近 600 GPU 小时（1,200 美元）。

<sup>4</sup>该模拟中从不执行任何模型生成的代码，模型也没有任何与外部系统交互的途径。在这个隔离测试环境里，被测模型获准使用一个并不执行所给代码的假 bash 工具；我们改为请另一个 LLM 依据对模拟世界的描述来近似该命令的结果。这些模拟并非对真实世界条件的完美刻画，因此也只是对模型在给定情境下会如何表现的不完美度量。
