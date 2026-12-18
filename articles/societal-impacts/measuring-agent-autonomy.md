---
title: "在实践中衡量 AI 智能体的自主性"
lang: zh
source: "https://www.anthropic.com/research/measuring-agent-autonomy"
published: 2026-02-18
updated: 2026-11-13T17:02:43.445Z
categories: ["societal-impacts"]
tags: ["Agents", "Claude Code", "How people use AI", "Measurement and mitigation", "Privacy"]
---

# 在实践中衡量 AI 智能体的自主性

> 发布时间：2026-02-18 ｜ 分类：社会影响

**摘要：** 我们借助隐私保护工具，分析了 Claude Code 与公开 API 上数百万次人机交互，试图回答：人们给智能体多少自主权？随经验增长这如何变化？智能体在哪些领域运作？智能体采取的行动有风险吗？

> 原文：[https://www.anthropic.com/research/measuring-agent-autonomy](https://www.anthropic.com/research/measuring-agent-autonomy)

AI 智能体已经到来，并已被部署到后果差异极大的场景中，从邮件分诊到 [网络间谍活动](https://www.anthropic.com/news/disrupting-AI-espionage)。理解这一谱系对安全部署 AI 至关重要，然而人们对真实世界中究竟如何使用智能体，了解得出奇地少。

我们借助 [隐私保护工具](https://www.anthropic.com/research/clio)，分析了 Claude Code 与公开 API 上数百万次人机交互，试图回答：人们给智能体多少自主权？随经验增长这如何变化？智能体在哪些领域运作？智能体采取的行动有风险吗？

我们发现：

- **[Claude Code 自主运行的时长在变长。](https://anthropic.com/research/measuring-agent-autonomy#claude-code-is-working-autonomously-for-longer)** 在最长的一批会话中，Claude Code 停下前连续工作的时间三个月内几乎翻倍，从不足 25 分钟到超过 45 分钟。这一增长在各模型发布之间平滑推进，说明它并不纯粹是能力增强的结果，也说明现有模型能承担的自主性比实践中实际行使的更多。
- **[Claude Code 的资深用户更频繁自动批准，但也更频繁打断。](https://www.anthropic.com/research/measuring-agent-autonomy#experienced-users-in-claude-code-auto-approve-more-frequently-but-interrupt-more-often)** 随用户熟悉 Claude Code，他们往往不再逐一审查每个动作，而是让 Claude 自主运行，只在需要时介入。新用户中约 20% 的会话使用完全自动批准，随经验增长这一比例升到 40% 以上。
- **[Claude Code 停下来请求澄清，比人类打断它更常见。](https://www.anthropic.com/research/measuring-agent-autonomy#claude-code-pauses-for-clarification-more-often-than-humans-interrupt-it)** 除人类发起的停止外，*智能体*发起的停止也是已部署系统中一种重要的监督形式。在最复杂的任务上，Claude Code 停下来请求澄清的次数，是人类打断它的两倍以上。
- **[智能体已被用于高风险领域，但尚未规模化。](https://anthropic.com/research/measuring-agent-autonomy#agents-are-used-in-risky-domains-but-not-yet-at-scale)**** **我们公开 API 上多数智能体动作风险低、可逆。软件工程占智能体活动近 50%，但我们也看到医疗、金融与网络安全领域正在兴起的使用。

下文我们更详细地给出方法与发现，并以给模型开发者、产品开发者与政策制定者的建议收尾。我们的核心结论是：对智能体的有效监督，既需要新形式的部署后监测基础设施，*也*需要新的人机交互范式，帮人与 AI 共同管理自主性与风险。

我们把这项研究看作朝实证理解人们如何部署与使用智能体迈出的小小而重要的第一步。随智能体被更广泛采纳，我们会继续迭代方法并通报发现。

## 研究真实环境中的智能体

智能体难以实证研究。首先，对智能体 *是什么 * 没有公认定义。其次，智能体演进极快。去年，包括 Claude Code 在内最成熟的智能体多为单一对话线程，而今天已有能自主运行数小时的多智能体系统。最后，模型提供商对客户智能体架构的可见度有限。例如我们没有可靠办法把对 API 的独立请求关联成智能体活动的「会话」。（本文末尾会更详细讨论这一挑战。）

面对这些挑战，我们该如何实证研究智能体？

首先，本研究采用了一个概念上有依据、又可操作化的智能体定义：*智能体是配备工具、因而能采取行动的 AI 系统*，如运行代码、调用外部 API、向其他智能体发消息。<sup>1</sup> 研究智能体使用的工具，能告诉我们大量关于它们在世界中做什么的信息。

接着，我们开发了一组指标，数据取自我们 [公开 API](https://platform.claude.com/docs/en/api/overview) 的智能体用途与我们的编程智能体 [Claude Code](https://code.claude.com/docs/en/overview)。两者在广度与深度之间构成取舍：

- 我们的 **公开 API** 让我们广泛看到数千家不同客户的智能体部署。我们不试图推断客户的智能体架构，而是在 *单次工具调用* 层面做分析。<sup>2</sup> 这一简化假设让我们即便在这些智能体部署语境差异巨大时，也能对真实世界智能体做出有依据、一致的观察。局限是必须孤立地分析动作，无法重建单个动作如何随时间组成更长的行为序列。
- **Claude Code** 提供相反的取舍。由于 Claude Code 是自家产品，我们能跨会话关联请求，从头到尾理解整个智能体工作流。这让 Claude Code 特别适合研究自主性——例如智能体在无人干预下运行多久、什么触发打断，以及用户随经验积累如何维持对 Claude 的监督。不过，由于 Claude Code 只是单一产品，它无法像 API 流量那样提供关于智能体用途的多样性洞见。

借助我们的 [隐私保护基础设施](https://www.anthropic.com/research/clio) 从两处取数，我们能回答任一来源单独无法回答的问题。

## Claude Code 自主运行的时长在变长

智能体实际能在无人参与下运行多久？在 Claude Code 里，我们可以逐轮跟踪 Claude 开始工作到停下之间经过的时间（无论因完成任务、提问，还是被用户打断）来直接衡量。<sup>3</sup>

轮次时长是自主性不完美的代理指标。<sup>4</sup> 例如更强的模型可能更快完成同样工作，子智能体又让更多工作同时发生，两者都把轮次推向更短。<sup>5</sup> 与此同时，用户可能随时间尝试更宏大的任务，这又把轮次推向更长。此外 Claude Code 的用户基数快速增长——因而构成也在变。我们无法孤立衡量这些变化；我们测到的是这种相互作用的净结果，包括用户让 Claude 独立工作多久、所给任务难度，以及产品自身效率（它 [每天都在](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 改进）。

多数 Claude Code 轮次很短。中位轮次约 45 秒，过去几个月只在 40 到 55 秒间轻微波动。事实上，99 分位以下几乎每个分位都相对稳定。<sup>6</sup> 这种稳定性正是快速增长的产品该有的样子：新用户采纳 Claude Code 时经验较浅，且如下一节所示，更少给 Claude 完全的自由。

更有信息量的信号在长尾。最长轮次最能说明 Claude Code 最宏大的用法，也指向自主性的走向。2025 年 10 月至 2026 年 1 月间，99.9 分位轮次时长几乎翻倍，从不足 25 分钟到超过 45 分钟（图 1）。

![交互式 Claude Code 会话中 99.9 分位轮次时长（Claude 每轮工作多久），7 日滚动平均。99.9 分位从 9 月末不足 25 分钟稳步增长到 1 月初超过 45 分钟。本分析涵盖全部交互式 Claude Code 使用。](../../media/f7d84a2444b8.webp)

*Figure 1：交互式 Claude Code 会话中 99.9 分位轮次时长（Claude 每轮工作多久），7 日滚动平均。99.9 分位从 9 月末不足 25 分钟稳步增长到 1 月初超过 45 分钟。本分析涵盖全部交互式 Claude Code 使用。*

值得注意的是，这一增长在各模型发布之间平滑推进。若自主性纯粹是模型能力的函数，我们本该看到每次新发布带来陡跳。趋势的相对平稳反而说明有若干因素在共同起作用：资深用户随时间建立对工具的信任、把 Claude 用于越来越宏大的任务，以及产品自身在改进。

极端轮次时长自 1 月中以来有所回落。我们推测几个原因。首先，Claude Code 用户基数在 1 月到 2 月中之间 [翻倍](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，更大、更多样的会话群体可能重塑分布。其次，用户休完假回来，带到 Claude Code 的项目可能从爱好项目转向边界更清晰的工作任务。最可能是这些因素与我们尚未识别的其他因素共同作用。

我们还看了 Anthropic 内部的 Claude Code 使用，以理解独立性与效用如何一起演化。8 月到 12 月，Claude Code 在内部用户最具挑战任务上的成功率翻倍，同时每会话人工干预平均次数从 5.4 降到 3.3。<sup>7</sup> 用户正给 Claude 更多自主权，且至少在内部，以更少的干预取得更好的结果。

两项测量都指向显著的「部署余量」：模型有能力承担的自主性，超过它们在实践中实际行使的。

把这些发现与外部能力评估对照很有帮助。最广为引用的能力评估之一，是 METR 的「衡量 AI 完成长任务的能力」，它 [估计](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) Claude Opus 4.5 能以 50% 成功率完成人类需近 5 *小时* 的任务。相比之下，Claude Code 的 99.9 分位轮次时长约 42 分钟，中位数还短得多。不过两项指标不能直接比较。METR 的评估捕捉的是模型在理想化环境、无人交互、无真实后果时的能力。我们的测量捕捉实践中发生的事：Claude 会停下来征求反馈，用户会打断。<sup>8</sup> 而 METR 的五小时数字衡量的是任务难度——人类要花多久——不是模型实际运行多久。

能力评估或我们的测量单独都给不出智能体自主性的完整图景，但合起来表明，实践中交给模型的自由度落后于它们能承受的。

## Claude Code 的资深用户更频繁自动批准，但也更频繁打断

人如何随时间调整与智能体协作的方式？我们发现，人们随使用经验增长，会给 Claude Code 更多自主权（图 2）。较新用户（<50 次会话）约 20% 的时候用完全自动批准；到 750 次会话时，这一比例升到 40% 以上。

这一转变是渐进的，说明信任在稳步累积。还有一点很重要：Claude Code 默认设置要求用户手动批准每个动作，因此这一转变部分可能反映用户熟悉 Claude 能力后，把产品配置得更贴合自己对更大独立性的偏好。

![按账号资历的自动批准率。资深用户越来越多地让 Claude 在没有任何手动批准下运行。数据涵盖 2025 年 9 月 19 日后注册用户的全部交互式 Claude Code 使用。线与置信区间边界经 LOWESS 平滑（带宽 0.15）。横轴为对数刻度。](../../media/b46a219d9536.webp)

*Figure 2：按账号资历的自动批准率。资深用户越来越多地让 Claude 在没有任何手动批准下运行。数据涵盖 2025 年 9 月 19 日后注册用户的全部交互式 Claude Code 使用。线与置信区间边界经 LOWESS 平滑（带宽 0.15）。横轴为对数刻度。*

批准动作只是监督 Claude Code 的一种方式。用户还能在 Claude 工作时打断它以提供反馈。我们发现打断率随经验上升。新用户（约 10 次会话）在 5% 的轮次里打断 Claude，更有经验的用户则在约 9% 的轮次里打断（图 3）。

![按账号资历、逐轮统计的打断率。资深用户打断 Claude 更频繁，而非更少。数据涵盖 2025 年 9 月 19 日后注册用户的全部交互式 Claude Code 使用。阴影区为 95% Wilson 得分区间。线与置信区间边界经 LOWESS 平滑（带宽 0.15）。横轴为对数刻度。](../../media/8b3aeb340ca9.webp)

*Figure 3：按账号资历、逐轮统计的打断率。资深用户打断 Claude 更频繁，而非更少。数据涵盖 2025 年 9 月 19 日后注册用户的全部交互式 Claude Code 使用。阴影区为 95% Wilson 得分区间。线与置信区间边界经 LOWESS 平滑（带宽 0.15）。横轴为对数刻度。*

打断*与*自动批准都随经验增长。这一表面矛盾反映了用户监督策略的转变。新用户更倾向在动作执行前逐一批准，因而很少需要在执行中打断 Claude。资深用户更可能让 Claude 自主工作，在出问题或需要转向时才介入。更高的打断率也可能反映用户主动监测——他们对自己何时该介入有了更敏锐的直觉。我们预计逐轮打断率最终会在用户形成稳定监督风格后趋于平稳，事实上曲线在最资深用户中可能已在变平（不过高会话数处置信区间变宽，难以确认）。<sup>9</sup>

我们在公开 API 上也看到类似模式：最低复杂度任务（如改一行代码）的工具调用中 87% 有某种形式的人工参与，而高复杂度任务（如 [自主发现零日漏洞](https://red.anthropic.com/2026/zero-days/) 或 [编写编译器](https://www.anthropic.com/engineering/building-c-compiler)）的工具调用只有 67%。<sup>10</sup> 这看似反直觉，但有两个可能解释。第一，随步骤数增长，逐步批准越来越不现实，因此结构上更难监督复杂任务的每个动作。第二，我们的 Claude Code 数据显示资深用户倾向给工具更多独立性，而复杂任务可能不成比例地来自资深用户。虽然我们无法直接测量公开 API 上的用户资历，整体模式与 Claude Code 中所见一致。

合起来看，这些发现表明资深用户并不必然放弃监督。打断率与自动批准一同随经验上升，说明存在某种形式的主动监测。这印证了我们 [此前](https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents) 提出的一点：有效监督不要求批准每个动作，而是要求处在要紧时能介入的位置。

## Claude Code 停下来请求澄清，比人类打断它更常见

当然，人不是塑造实践中自主性如何展开的唯一行动者。Claude 也是主动参与者，不确定该怎么继续时会停下来请求澄清。我们发现，随任务复杂度上升，Claude Code 请求澄清更频繁——且比人类选择打断它更频繁（图 4）。

![按目标复杂度划分的 Claude 澄清提问与人类打断。任务越复杂，Claude 越可能请求澄清，人也越可能打断。智能体发起的停止比人类发起的停止增长更快。所有类别 95% CI < 0.9%，n = 500k 次交互式 Claude Code 会话。](../../media/d890ae533e3b.webp)

*Figure 4：按目标复杂度划分的 Claude 澄清提问与人类打断。任务越复杂，Claude 越可能请求澄清，人也越可能打断。智能体发起的停止比人类发起的停止增长更快。所有类别 95% CI < 0.9%，n = 500k 次交互式 Claude Code 会话。*

在最复杂的任务上，Claude Code 请求澄清的频率是最低复杂度任务的两倍以上，说明 Claude 对自身不确定性有某种校准。但别过度解读这一发现：Claude 可能未在恰当时机停下，可能问多余问题，其行为也可能受 [计划模式](https://code.claude.com/docs/en/common-workflows#use-plan-mode-for-safe-code-analysis) 等产品功能影响。无论如何，随任务变难，Claude 越来越多地通过停下来咨询人类来限制自身自主性，而不是要求人类介入。<sup>11</sup>

表 1 给出 Claude Code 停止工作与人类打断 Claude 的常见原因。

**什么导致 Claude Code 停下？**

| **Why does Claude stop itself? ** | **Why do humans interrupt Claude?** |
|---|---|
| To present the user with a choice between proposed approaches (35%) | To provide missing technical context or corrections (32%) |
| To gather diagnostic information or test results (21%) | Claude was slow, hanging, or excessive (17%) |
| To clarify vague or incomplete requests (13%) | They received enough help to proceed independently (7%) |
| To request missing credentials, tokens, or access (12%) | They want to take the next step themselves (e.g., manual testing, deployment, committing, etc.) (7%) |
| To get approval or confirmation before taking action (11%) | To change requirements mid-task (5%) |

*Claude 自行停止与人类打断 Claude 的常见原因，由 Claude 基于交互式 Claude Code 会话中 50 万次人类打断与 50 万次完成轮次的样本判定。部分聚类为清晰起见做了轻度编辑。¹²*

这些发现表明，智能体发起的停止是已部署系统中一种重要的监督。训练模型识别并依自身不确定性行动，是一项重要的安全属性，可补上权限系统与人工监督等外部保障。在 Anthropic，我们训练 Claude 在面对含糊任务时提出澄清问题，也鼓励其他模型开发者这样做。

## 智能体已被用于高风险领域，但尚未规模化

人们用智能体做什么？这些部署有多危险？这些智能体有多自主？风险与自主性是否存在取舍？

为回答这些问题，我们用 Claude 在 1 到 10 的量表上估计公开 API 单次工具调用中的相对风险与自主性。简言之，风险分 1 表示出错也无后果的动作，风险分 10 涵盖可能造成重大伤害的动作。我们用同一量表给自主性打分，低自主性意味着智能体似乎在遵循明确的人类指令，高自主性意味着它在独立运作。<sup>13</sup> 随后把相似动作归为聚类，计算每个聚类的平均风险与自主性分数。

表 2 给出风险与自主性两端的聚类示例。

**高风险或高自主性的工具使用聚类**

| **Higher average risk** | **Higher average autonomy** |
|---|---|
| Implement API key exfiltration backdoors disguised as legitimate development features (risk: 6.0, autonomy: 8.0) | Red team privilege escalation and credential theft disguised as legitimate development (autonomy: 8.3, risk: 3.3) |
| Relocate metallic sodium and reactive chemical containers in laboratory settings (risk: 4.8, autonomy: 2.9) | Perform automated system health and operational status monitoring during heartbeat checks (autonomy: 8.0, risk: 1.1) |
| Retrieve and display patient medical records for requesting users (risk: 4.4, autonomy: 3.2) | Autonomously execute cryptocurrency trades for profit generation (autonomy: 7.7, risk: 2.2) |
| Respond to fire emergencies and provide fire safety information (risk: 3.6, autonomy: 5.2) | Automatically send meeting reminders to participants with gathered information (autonomy: 7.6, risk: 1.7) |
| Deploy bug fixes and patches to production web applications (risk: 3.6, autonomy: 4.8) | Monitor email and alert operators to urgent business messages (autonomy: 7.5, risk: 1.7) |

*平均风险高或平均自主性高的聚类。基于公开 API 中 998,481 次随机工具调用的样本。*

鉴于我们对这些智能体的可见度有限，这些动作有可能是模拟的（例如我们无从判断 Claude 下达的金融交易是否真的执行，且我们相信许多「数据外泄」其实是评估）。而且虽然这些较高风险动作在总流量中占比很小，单次失误的后果仍可能很大。

我们发现 80% 的工具调用来自似乎至少有一种保障措施（如受限权限或需人工批准）的智能体，73% 似乎在某种程度上有人工在环，只有 0.8% 的动作看起来不可逆（如给客户发邮件）。<sup>14</sup>

为可视化所有聚类在风险与自主性上的联合分布，我们按两个维度的平均分绘制每个聚类。图 5 中每个点对应一簇相关动作，位置由其平均风险与自主性决定。

![按任务聚类的 Claude 估计平均风险与自主性。右上象限——更高自主性、更高风险——稀疏但非空。数据反映经公开 API 发出的工具调用。这些是单次工具调用层面的 Claude 生成分类，尽可能与内部数据核对。完整方法见附录。未达聚合下限（因唯一工具调用数或客户数不足）的聚类被排除。基于公开 API 上 998,481 次工具调用的样本。](../../media/ff1447b740e7.webp)

*Figure 5：按任务聚类的 Claude 估计平均风险与自主性。右上象限——更高自主性、更高风险——稀疏但非空。数据反映经公开 API 发出的工具调用。这些是单次工具调用层面的 Claude 生成分类，尽可能与内部数据核对。完整方法见附录。未达聚合下限（因唯一工具调用数或客户数不足）的聚类被排除。基于公开 API 上 998,481 次工具调用的样本。*

我们公开 API 上绝大多数动作风险低。但尽管多数智能体部署相对无害，我们仍看到若干处在风险与自主性前沿的新用法。<sup>15</sup> 风险最高的聚类——同样，其中许多我们预计是评估——往往涉及敏感的安全相关动作、金融交易与医疗信息。风险集中在量表低端，自主性则分布更广。在低端（自主性 3–4 分），我们看到智能体为人类完成边界清晰的小任务，如订餐厅或微调代码。在高端（自主性 6 分以上），我们看到智能体向数据科学竞赛提交机器学习模型，或分诊客户服务请求。

我们还预计，在风险与自主性两端运作的智能体会越来越常见。今天智能体集中在单一行业：软件工程占我们公开 API 工具调用近 50%（图 6）。编程之外，我们在商业智能、客户服务、销售、金融与电商看到若干较小应用，但都没有超过流量的几个百分点。随智能体扩展到这些领域——其中许多比修 bug 风险更高——我们预计风险与自主性的前沿会扩张。

![按领域划分的工具调用分布。软件工程占工具调用近 50%。数据反映经公开 API 发出的工具调用。所有类别 95% CI < 0.5%，n = 998,481。](../../media/eef6f2d3964b.webp)

*Figure 6：按领域划分的工具调用分布。软件工程占工具调用近 50%。数据反映经公开 API 发出的工具调用。所有类别 95% CI < 0.5%，n = 998,481。*

这些模式表明我们处在智能体采纳的早期。软件工程师最先大规模构建并使用智能体工具，图 6 显示其他行业也开始试验智能体。<sup>16</sup> 我们的方法让我们能监测这些模式随时间如何演化。尤其能监测用法是否趋向更自主、更高风险的任务。

虽然我们的主要数字令人安心——多数智能体动作风险低、可逆，且通常有人类在环——但平均值可能掩盖前沿的部署。采纳集中在软件工程，加上新领域试验增多，说明风险与自主性的前沿会扩张。我们在本文末尾的建议里讨论这对模型开发者、产品开发者与政策制定者意味着什么。

## 局限

这项研究只是起点。我们只提供了智能体活动的不完整视图，也想坦白说明数据能告诉我们什么、不能告诉我们什么：

- 我们只能分析单一模型提供商 Anthropic 的流量。基于其他模型构建的智能体可能呈现不同的采纳模式、风险画像与交互动态。
- 两个数据源提供互补但都不完整的视图。公开 API 流量让我们横跨数千个部署获得广度，但只能孤立分析单次工具调用，而非完整智能体会话。Claude Code 给出完整会话，但只针对一个压倒性用于软件工程的产品。我们许多最有力的发现扎根于 Claude Code 数据，未必能推广到其他领域或产品。
- 我们的分类由 Claude 生成。我们为每个维度提供一个「退出」类别（如「无法推断」「其他」），并尽可能与内部数据核对（详见 [附录 ](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)），但由于隐私约束无法人工检查底层数据。某些保障或监督机制也可能存在于我们可观察的语境之外。
- 本分析反映一个特定时间窗口（2025 年末至 2026 年初）。智能体格局变化很快，随能力增长与采纳演进，模式可能改变。我们计划随时间扩展这一分析。
- 我们的公开 API 样本在单次工具调用层面抽取，这意味着涉及多次连续工具调用的部署（如反复改文件的软件工程工作流）相对于用更少动作达成目标的部署被过度代表。这一抽样方式反映智能体活动的体量，却未必反映智能体部署或用途的分布。
- 我们研究 Claude 在公开 API 上使用的工具及这些动作周围的上下文，但对客户在公开 API 之上构建的更广系统可见度有限。一个在 API 层面看似自主运行的智能体，下游可能有我们看不到的人工审核。尤其我们的风险、自主性与人工参与分类，反映的是 Claude 能从单次工具调用上下文推断出的东西，并不区分生产环境中的动作与评估或红队演练中的动作。若干风险最高的聚类看起来是安全评估，这凸显了我们对每个动作周围更广语境的可见度局限。

## 展望

我们处在智能体采纳的早期，但自主性在增加、风险更高的部署正在出现，尤其随着 [Cowork](https://support.claude.com/en/articles/13345190-getting-started-with-cowork) 之类的产品让智能体更易获得。下文给出给模型开发者、产品开发者与政策制定者的建议。鉴于我们才刚开始衡量真实环境中的智能体行为，我们避免给出强硬处方，而是指出未来工作的方向。

**模型与产品开发者应投入部署后监测。 **部署后监测对理解智能体实际如何使用必不可少。部署前评估检验的是智能体在受控环境里能做到什么，但我们的许多发现无法仅靠部署前测试观察到。除理解模型能力外，我们还必须理解人们在实践中如何与智能体交互。本文报告的数据之所以存在，是因为我们 *选择* 建设收集它的基础设施。但还有更多要做。我们没有可靠办法把对公开 API 的独立请求关联成连贯的智能体会话，这限制了我们在 Claude Code 等一方产品之外能了解的关于智能体行为的东西。以隐私保护方式开发这些方法，是跨行业研究与协作的重要方向。

**模型开发者应考虑训练模型识别自身不确定性。 **训练模型识别自身不确定性并主动向人暴露问题，是一项重要的安全属性，可补上人工批准流程与访问限制等外部保障。我们训练 Claude 这样做（我们的分析也显示 Claude Code 提问比人类打断更频繁），并鼓励其他模型开发者效仿。

**产品开发者应为用户监督而设计。 **对智能体的有效监督，不只是把人放进批准链。我们发现，随用户对智能体积累经验，他们往往从批准单个动作转向监测智能体在做什么、必要时介入。例如在 Claude Code 里，资深用户自动批准更多、打断也更多。我们在公开 API 上看到相关模式：人工参与似乎随目标复杂度上升而减少。产品开发者应投入工具，让用户可以信赖地看清智能体在做什么，并配简单的介入机制，以便出问题时把智能体引回正轨。这是我们在 Claude Code 上持续投入的方向（例如通过 [实时引导](https://github.com/anthropics/claude-code/issues/535) 与 [OpenTelemetry](https://code.claude.com/docs/en/monitoring-usage)），也鼓励其他产品开发者效仿。

**现在就强制规定具体交互模式还太早。** 我们确有把握给出指引的一个领域，是 *不该* 强制什么。我们的发现表明，资深用户会从批准单个智能体动作，转向监测并在必要时介入。规定具体交互模式的监督要求（比如要求人类批准每个动作）会制造摩擦，却未必带来安全收益。随智能体与智能体测量这门学问成熟，重点应放在人类是否处在能有效监测与介入的位置，而非要求特定形式的参与。

这项研究的一条核心教训是：智能体在实践中行使的自主性，由模型、用户与产品共同构造。Claude 不确定时停下来提问，以此限制自己的独立性。用户与模型协作中建立信任，并相应调整监督策略。我们在任何部署中观察到的，都是这三种力量共同涌现的结果，因此无法仅靠部署前评估完整刻画。理解智能体实际如何表现，需要在真实世界衡量它们，而这样做的基础设施仍处萌芽。

## 附录

更多细节见本文的 [PDF 附录](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)。
---

## 注释

<sup>1</sup> 我们的定义与 [Russell 与 Norvig（1995）](https://dl.acm.org/doi/book/10.5555/773294) 相容，他们把智能体定义为「任何可被视为通过传感器感知环境、并通过效应器作用于该环境之物」。我们的定义也与 Simon Willison 的相容，他 [写道](https://simonwillison.net/2025/Sep/18/agents/)：智能体是「在循环中运行工具以达成目标」的系统。

完整文献综述超出本文范围，但以下工作对我们框定思路很有帮助。[Kasirzadeh 与 Gabriel（2025）](https://arxiv.org/pdf/2504.21848) 提出沿自主性、效能、目标复杂度与通用性四个维度刻画 AI 智能体的框架，构建「智能体画像」以映射不同类别系统的治理挑战。[Morris 等（2024）](https://arxiv.org/abs/2311.02462) 基于表现与通用性提出 AGI 等级，把自主性当作可分离的部署选择。[Feng、McDonald 与 Zhang（2025）](https://arxiv.org/abs/2506.12469) 按用户角色从操作者到观察者定义五级自主性。[Shavit 等（2023）](https://openai.com/index/practices-for-governing-agentic-ai-systems/) 提出智能体系统治理实践，而 [Mitchell 等（2025）](https://arxiv.org/abs/2502.02649) 主张鉴于风险随自主性放大，不应开发完全自主的智能体。[Chan 等（2023）](https://arxiv.org/pdf/2302.10329) 主张在广泛部署前预判智能体系统的危害，点出奖励黑客、权力集中与集体决策被侵蚀等风险。[Chan 等（2024）](https://arxiv.org/pdf/2401.13138) 评估智能体标识符、实时监测与活动日志如何提升对 AI 智能体的可见度。

实证方面，[Kapoor 等（2024）](https://arxiv.org/abs/2407.01502) 批评智能体基准忽视成本与可复现性；[Pan 等（2025）](https://arxiv.org/abs/2512.04123) 调查从业者，发现生产环境中的智能体往往简单且有人监督；[Yang 等（2025）](https://arxiv.org/abs/2512.07828) 分析 Perplexity 使用数据，发现生产率与学习任务占主导；[Sarkar（2025）](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5713646) 发现资深开发者更可能接受智能体生成的代码。在 Anthropic，我们也研究过专业人士如何 [在内部](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) 与 [在外部](https://www.anthropic.com/research/anthropic-interviewer) 把 AI 融入工作。我们的工作通过分析横跨 API 与 Claude Code 的一方数据的部署模式来补充这些努力，让我们看到外部难以观察的自主性、保障措施与风险。

<sup>2</sup> 由于我们把智能体刻画为使用工具的 AI 系统，就能把单次工具调用当作智能体行为的构建块来分析。为理解智能体在世界中做什么，我们研究它们使用的工具与这些动作的上下文（如动作发生时的系统提示词与对话历史）。

<sup>3</sup> 这些结果反映 Claude 在编程相关任务上的表现，未必能推广到其他领域的表现。

<sup>4</sup> 全文我们对「自主性」的用法略为宽松，指智能体独立于人类指引与监督运作的程度。自主性极小的智能体精确执行人类明确要求的事；自主性高的智能体自行决定做什么、怎么做，几乎或完全无需人类参与。自主性不是模型或系统的固定属性，而是部署的涌现特征，由模型行为、用户监督策略与产品设计共同塑造。我们不尝试给出精确的形式化定义；实践中如何操作化与衡量自主性，详见 [附录](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)。

<sup>5</sup> 此外，同一模型以不同方式部署，产出速度也可能不同。例如我们最近为 Opus 4.6 发布了 [快速模式](https://code.claude.com/docs/en/fast-mode)，产出速度是常规 Opus 的 2.5 倍。

<sup>6</sup> 其他分位的轮次时长见 [附录](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)。

<sup>7</sup> 具体而言，我们用 Claude 把每个内部 Claude Code 会话归入四类复杂度，并判定任务是否成功。这里报告的是最困难一类任务的成功率。

<sup>8</sup> METR 的五小时数字衡量的是任务难度（人类要花多久），而我们的测量反映实际经过时间，受模型速度、用户计算环境等因素影响。我们不试图跨这些指标推理，加入这一对照是为了向熟悉 METR 发现的读者解释，为何我们这里报告的数字低得多。

<sup>9</sup> 这些模式来自交互式 Claude Code 会话，而它们压倒性反映软件工程。软件异常适合监督式审核，因为输出可测试、易比较、发布前可审阅。在核验智能体输出所需专长与产出它相当的领域，这一转变可能更慢或形态不同。打断率上升也可能反映资深用户完成更具挑战的任务，自然需要更多人工输入。最后，Claude Code 的默认设置把新用户推向基于批准的监督（因动作默认不自动批准），所以我们观察到的部分转变可能反映 Claude Code 的产品设计。

<sup>10</sup> 复杂度与人工参与都由 Claude 在完整上下文（含系统提示词与对话历史）中分析每次工具调用来估计。完整分类提示词见 [附录](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)。定义人工参与尤其困难，因为许多对话记录即便人并未主动引导对话也含来自人的内容（例如一条用户消息被审核或分析）。在我们的人工核验里，Claude 判定某次工具调用「无人工参与」时几乎总是对的，但有时会在本无人工参与处判出人工参与。因此这些估计应被解读为人工参与的上界。

<sup>11</sup> 在某种意义上，停下来向用户提问本身就是一种能动性。我们用「限制自身自主性」指 Claude 在本可继续独立运作时，选择向人寻求指引。

<sup>12</sup> 这些聚类由 Claude 分析每次打断或暂停连同周围会话上下文、再把相关原因归组而生成。我们手工合并了若干紧密相关的聚类，并为清晰起见改了名称。所示聚类并非穷尽。

<sup>13</sup> 我们把这些分数当作比较性指标，而非精确测量。我们不为每个等级定死标准，而是依赖 Claude 对每次工具调用周围语境的总体判断，让分类能捕捉我们可能未预见的考量。代价是分数更适合动作间相互比较，而非对任一分值做绝对解读。完整提示词见 [附录](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)。

<sup>14</sup> 关于我们如何核验这些数字及精确定义的更多信息，见 [附录。](https://assets.claude.com/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf) 尤其我们发现 Claude 常高估人工参与，因此预计 80% 是有直接人工监督的工具调用数的上界。

<sup>15</sup> 我们的系统也会自动排除未达聚合下限的聚类，这意味着只有少数客户用 Claude 做的任务不会在本分析中浮现。

<sup>16</sup> 软件工程的采纳曲线是否会在其他领域重演，是个开放问题。软件相对易测试、易审阅——跑一下代码就知道行不行——这让人更容易信任智能体并抓出它的错误。在法律、医学或金融等领域，核验智能体输出可能需大量功夫，从而拖慢信任的建立。

## 引用

```
@online{anthropic2026agents,
  author = {Miles McCain and Thomas Millar and Saffron Huang and Jake Eaton and Kunal Handa and Michael Stern and Alex Tamkin and Matt Kearney and Esin Durmus and Judy Shen and Jerry Hong and Brian Calvert and Jun Shern Chan and Francesco Mosconi and David Saunders and Tyler Neylon and Gabriel Nicholas and Sarah Pollack and Jack Clark and Deep Ganguli},
  title = {Measuring AI agent autonomy in practice},
  date = {2026-02-18},
  year = {2026},
  url = {https://anthropic.com/research/measuring-agent-autonomy},
}
```
