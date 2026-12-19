---
title: "「思考」工具：让 Claude 在复杂的工具使用场景中停下来思考"
lang: zh
source: "https://www.anthropic.com/research/claude-think-tool"
published: 2025-03-20
updated: 2026-10-13T18:12:04Z
categories: ["engineering"]
tags: ["Tool use", "Reasoning", "Agents", "Benchmarks", "Context engineering"]
---

# 「思考」工具：让 Claude 在复杂的工具使用场景中停下来思考

> 发布时间：2025-03-20 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/claude-think-tool](https://www.anthropic.com/research/claude-think-tool)

<b>扩展思考更新</b>（2025-12-15）

自最初发布以来，扩展思考能力已有改进，因此在多数情况下我们建议改用该功能，而非专门的思考工具。扩展思考带来相似的收益——给 Claude 空间去推理复杂问题——且集成度与表现更好。实现细节请参阅我们的扩展思考文档。

---

在持续增强 Claude 复杂问题求解能力的过程中，我们发现了一种特别有效的做法：「思考」工具，它在复杂任务期间为结构化思考开辟专门空间。

这一简单却强大的技巧——如下文所述，它不同于 Claude 新的「[扩展思考](https://www.anthropic.com/research/visible-extended-thinking)」能力（[扩展思考实现细节](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)见此处）——已让 Claude 的智能体工具使用能力显著提升。这包括遵循策略、作出一致决策、处理多步问题，而实现开销极小。

本文中，我们将探讨如何在不同应用中实现「思考」工具，并基于经核验的基准结果为开发者分享实践指导。

## 什么是「思考」工具？

借助「思考」工具，我们让 Claude 能够在得出最终答案的过程中，加入一个有自己专属空间的额外思考步骤。

虽然听上去与扩展思考相似，却是不同概念。扩展思考关乎 Claude 开始生成回复之前做什么：在行动前深入考虑并反复打磨计划。「思考」工具则让 Claude 在开始生成回复之后，能加入一步停下来思考它是否具备继续推进所需的全部信息。这在执行长串工具调用或与用户进行长程多步对话时尤其有用。

这让「思考」工具更适合以下情形：Claude 仅凭用户查询无法获得组织回复所需的全部信息，且需要处理外部信息（例如工具调用结果中的信息）。Claude 用「思考」工具所做的推理，不如扩展思考所能得到的那样全面，而是更聚焦于模型发现的<i>新</i>信息。

对于较简单的工具使用场景，如非顺序的工具调用或直接的指令遵循，我们推荐扩展思考。当你不需要 Claude 调用工具时，扩展思考在编码、数学、物理等用例中也很有用。「思考」工具更适合 Claude 需要调用复杂工具、在长串工具调用中仔细分析工具输出、在带有详细准则的策略密集环境中导航、或作出每一步都建立在前一步之上且失误代价高昂的顺序决策之时。

以下是取自 [τ-Bench](https://arxiv.org/abs/2406.12045) 标准工具规范格式的一个示例实现：

```
{
  "name": "think",
  "description": "Use the tool to think about something. It will not obtain new information or change the database, but just append the thought to the log. Use it when complex reasoning or some cache memory is needed.",
  "input_schema": {
    "type": "object",
    "properties": {
      "thought": {
        "type": "string",
        "description": "A thought to think about."
      }
    },
    "required": ["thought"]
  }
}
```

## τ-Bench 上的表现

我们用 τ-bench（tau-bench）评估了「思考」工具，这是一个综合基准，旨在测试模型在真实客服场景中使用工具的能力，「思考」工具属于该评测标准环境的一部分。

τ-bench 评估 Claude 的如下能力：

- 与模拟用户进行真实对话
- 一致地遵循复杂的客服智能体策略准则
- 使用多种工具访问并操作环境数据库

τ-bench 使用的主要评测指标是 pass^<i>k</i>，它衡量某一给定任务的全部 <i>k</i> 次独立试验均成功的概率，并对所有任务取平均。与其他大语言模型评测中常见的 pass@<i>k</i> 指标（衡量 <i>k</i> 次试验中是否至少一次成功）不同，pass^<i>k</i> 评估的是一致性与可靠性——对必须始终如一遵守策略的客服应用而言，这是关键品质。

### 性能分析

我们的评测比较了若干不同配置：

1. 基线（无「思考」工具，无扩展思考模式）
1. 仅扩展思考模式
1. 仅「思考」工具
1. 「思考」工具加优化提示词（针对航司领域）

结果显示，当 Claude 3.7 有效使用「思考」工具时，在基准的「航司」与「零售」客服领域均取得显著改进：

- <b>航司领域</b>：「思考」工具加优化提示词在 pass^1 指标上达到 0.570，而基线仅为 0.370——相对提升 54%；
- <b>零售领域</b>：仅「思考」工具即达到 0.812，基线为 0.783。

![Claude 3.7 Sonnet 在 Tau-Bench 评测「航司」领域上、四种不同配置下的表现。](../../media/6b1a6a57b611.webp)

<em>Claude 3.7 Sonnet 在 Tau-Bench 评测「航司」领域上、四种不同配置下的表现。</em>

<b>Claude 3.7 Sonnet 在 Tau-Bench 评测「航司」领域上的表现</b>

| 配置 | <i>k</i>=1 | <i>k</i>=2 | <i>k</i>=3 | <i>k</i>=4 | <i>k</i>=5 |
|---|---|---|---|---|---|
| “Think” + 提示词 | 0.584 | 0.444 | 0.384 | 0.356 | 0.340 |
| 「思考」 | 0.404 | 0.254 | 0.186 | 0.140 | 0.100 |
| 扩展思考 | 0.412 | 0.290 | 0.232 | 0.192 | 0.160 |
| 基线 | 0.332 | 0.206 | 0.148 | 0.116 | 0.100 |

<em>四种不同配置下的评测结果。分数为比例。</em>

航司领域的最佳表现来自把「思考」工具与优化提示词搭配使用，该提示词给出分析客户请求时可用的推理方式示例。以下是优化提示词的一个示例：

```
$69
```

特别有意思的是各种方法之间的比较。把「思考」工具与优化提示词搭配使用，效果显著优于扩展思考模式（后者的表现与未经提示的「思考」工具相近）。仅使用「思考」工具（不加提示）比基线有所提升，但仍不及优化方案。

「思考」工具与优化提示的组合以明显优势带来最强表现，很可能源于基准中 [航司策略](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/airline/wiki.md)部分的高度复杂，模型在此从「如何思考」的示例中最为受益。

在零售领域，我们也测试了多种配置，以理解每种方法的具体影响

![Claude 3.7 Sonnet 在 Tau-Bench 评测「零售」领域上、三种不同配置下的表现。](../../media/eaa55327bb3a.webp)

<em>Claude 3.7 Sonnet 在 Tau-Bench 评测「零售」领域上、三种不同配置下的表现。</em>

<b>Claude 3.7 Sonnet 在 Tau-Bench 评测「零售」领域上的表现</b>

| 配置 | <i>k</i>=1 | <i>k</i>=2 | <i>k</i>=3 | <i>k</i>=4 | <i>k</i>=5 |
|---|---|---|---|---|---|
| “Think” + 无提示词 | 0.812 | 0.735 | 0.685 | 0.650 | 0.626 |
| 扩展思考 | 0.770 | 0.681 | 0.623 | 0.581 | 0.548 |
| 基线 | 0.783 | 0.695 | 0.643 | 0.607 | 0.583 |

<em>三种不同配置下的评测结果。分数为比例。</em>

即便不加额外提示，「思考」工具也取得了 0.812 的最高 pass^1 分数。相较航司领域，[零售策略](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md)明显更易导航，Claude 只需有一个思考空间、无需进一步指引便能提升。

### τ-Bench 分析的关键洞见

我们的详细分析揭示了若干有助于有效实现「思考」工具的规律：

1. <b>在困难领域，提示词影响显著</b>。仅让「思考」工具可用或许能带来一定提升，但配上优化提示词，在困难领域会产生大幅更好的结果。不过较容易的领域可能只需能使用「思考」即可受益。
1. <b>各次试验间一致性提升</b>。「思考」带来的改进在 pass^k 一直到 k=5 都得以保持，说明该工具帮助 Claude 更有效地处理边缘情形与异常场景。

## SWE-Bench 上的表现

在评估 Claude 3.7 Sonnet 时，我们给 SWE-bench 配置加入了类似的「思考」工具，助力取得 0.623 的当时最优成绩。改编后的「思考」工具定义如下：

```
{
  "name": "think",
  "description": "Use the tool to think about something. It will not obtain new information or make any changes to the repository, but just log the thought. Use it when complex reasoning or brainstorming is needed. For example, if you explore the repo and discover the source of a bug, call this tool to brainstorm several unique ways of fixing the bug, and assess which change(s) are likely to be simplest and most effective. Alternatively, if you receive some test results, call this tool to brainstorm ways to fix the failing tests.",
  "input_schema": {
    "type": "object",
    "properties": {
      "thought": {
        "type": "string",
        "description": "Your thoughts."
      }
    },
    "required": ["thought"]
  }
}
```

我们的实验（<i>n</i>=30 个带「思考」工具的样本，<i>n</i>=144 个不带该工具的样本）显示，加入该工具的孤立效应平均使表现提升 1.6%（Welch <i>t</i> 检验：<i>t</i>(38.89) = 6.71，<i>p</i> < .001，<i>d</i> = 1.47）。

## 何时使用「思考」工具

基于这些评测结果，我们识别出 Claude 从「思考」工具中受益最多的具体场景：

1. <b>工具输出分析。</b>当 Claude 需要在行动前仔细处理此前工具调用的输出，且可能需要在方法上回退时；
1. <b>策略密集环境</b>。当 Claude 需要遵循详细准则并核验合规时；以及
1. <b>顺序决策</b>。当每个动作都建立在前序动作之上且失误代价高昂时（常见于多步领域）。

## 实现最佳实践

为充分发挥「思考」工具在 Claude 上的效果，我们基于 τ-bench 实验推荐以下实现做法。

### 1. 用领域专属示例作策略性提示

最有效的做法是就何时以及如何使用「思考」工具给出清晰指令，例如 τ-bench 航司领域所用的那一条。提供贴合你具体用例的示例，能显著提升模型使用「思考」工具的有效性：

- 推理过程中期望的详细程度；
- 如何把复杂指令拆解为可执行步骤；
- 处理常见场景的决策树；以及
- 如何核查是否已收集齐全部必要信息。

### 2. 把复杂指引放进系统提示词

我们发现，当关于「思考」工具的指令较长和/或较复杂时，把它们放进系统提示词比放在工具描述本身更有效。这种做法提供了更宽广的上下文，帮助模型把思考过程更好地融入整体行为。

## 何时<i>不</i>该使用「思考」工具

尽管「思考」工具可带来可观提升，它并不适用于所有工具使用场景，且以增加提示词长度与输出令牌为代价。具体而言，我们发现「思考」工具在以下用例中毫无改善：

1. <b>非顺序的工具调用</b>。若 Claude 只需一次工具调用或多次并行调用即可完成任务，加入「思考」不太可能带来任何提升。
1. <b>简单的指令遵循</b>。当 Claude 需遵守的约束不多、其默认行为已足够好时，额外的「思考」不太可能带来收益。

## 开始使用

「思考」工具是对 Claude 实现的一项简单补充，只需几步便能带来可观提升：

1. <b>用智能体工具使用场景做测试。</b>从有挑战的用例入手——即 Claude 目前在策略合规或长串工具调用中的复杂推理上表现吃力的那些。
1. <b>加入工具定义。</b>实现一个贴合你领域的「思考」工具。它所需代码极少，却能启用更结构化的推理。也可考虑把关于何时及如何使用该工具的指令连同与你领域相关的示例，一并写入系统提示词。
1. <b>监控并打磨。</b>观察 Claude 在实践中如何使用该工具，并调整提示词以鼓励更有效的思考模式。

最妙的是，加入这个工具在性能结果方面几乎没有下行风险。除非 Claude 决定使用它，它不改变外部行为，也不干扰你现有的工具或工作流。

## 结论

我们的研究表明，「思考」工具能显著提升 Claude 3.7 Sonnet<sup>1</sup> 在需要遵循策略、且需在长串工具调用中推理的复杂任务上的表现。「思考」并非放之四海皆准的方案，但对合适的用例收益可观，而实现复杂度极低。

我们期待看到你如何用「思考」工具，基于 Claude 构建更强大、更可靠、更透明的 AI 系统。
---

## 注释

<sup>1</sup>虽然我们的 τ-Bench 结果聚焦于「思考」工具对 Claude 3.7 Sonnet 的提升，实验显示 Claude 3.5 Sonnet（新版）在与 3.7 Sonnet 相同的配置下同样能取得性能增益，表明这一改进也可推广到其他 Claude 模型。
