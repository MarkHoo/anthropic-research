---
title: "揭开 AI 智能体评估的神秘面纱"
lang: zh
source: "https://www.anthropic.com/research/demystifying-evals-for-ai-agents"
published: 2026-01-09
updated: 2026-10-18T21:26:21Z
categories: ["engineering"]
tags: ["Agents", "Measurement and mitigation", "Benchmarks", "Claude Code", "Tool use"]
---

# 揭开 AI 智能体评估的神秘面纱

> 发布时间：2026-01-09 ｜ 分类：工程

**摘要：** 关于如何为真实部署中各类智能体架构与用例设计更严谨、更有用的评估的指引。

> 原文：[https://www.anthropic.com/research/demystifying-evals-for-ai-agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 引言

好的评估帮助团队更有信心地交付 AI 智能体。没有评估，很容易陷进反应式循环——只在生产环境里发现问题，而修好一个故障又造出别的。评估让问题与行为变化在影响用户之前就显现出来，其价值会在智能体的整个生命周期里不断累积。

正如我们在[《构建有效的智能体》](https://www.anthropic.com/engineering/building-effective-agents)中所述，智能体跨许多轮次运作：调用工具、改动状态、依据中间结果调整。让 AI 智能体有用的同一批能力——自主性、智能与灵活性——也让它们更难评估。

通过我们的内部工作，以及与处于智能体开发前沿的客户合作，我们学会了如何为智能体设计更严谨、更有用的评估。以下是在真实部署中、跨一系列智能体架构与用例被证明有效的做法。

## 评估的结构

一项**评估**（「eval」）是给 AI 系统的测试：给 AI 一个输入，再对其输出套用评分逻辑来衡量成功。本文聚焦可在开发期运行、无需真实用户的**自动化评估**。

**单轮评估**很直白：一条提示词、一个回答、一套评分逻辑。对更早的大语言模型，单轮、非智能体评估是主要评估方法。随着 AI 能力进步，**多轮评估**越来越常见。

![在简单评估里，智能体处理一条提示词，评分器检查输出是否符合预期。在更复杂的多轮评估里，一个编程智能体收到工具、一项任务（此处是构建 MCP 服务器）与一个环境，执行一轮「智能体循环」（工具调用与推理），并用实现改动环境。随后评分用单元测试来验证可工作的 MCP 服务器。](../../media/7159f6d4fc29.webp)

*在简单评估里，智能体处理一条提示词，评分器检查输出是否符合预期。在更复杂的多轮评估里，一个编程智能体收到工具、一项任务（此处是构建 MCP 服务器）与一个环境，执行一轮「智能体循环」（工具调用与推理），并用实现改动环境。随后评分用单元测试来验证可工作的 MCP 服务器。*

**智能体评估**还要更复杂。智能体跨许多轮次使用工具，改动环境中的状态并边走边调整——这意味着错误会传播并叠加。前沿模型还能找到超出静态评估边界的创造性解法。例如，Opus 4.5 解一道[𝜏2-bench](https://github.com/sierra-research/tau2-bench) 中关于订机票的问题时，[发现](https://www.anthropic.com/news/claude-opus-4-5)了政策里的一个漏洞。按评估的写法它「失败」了，实际上却为用户给出了更好的解法。

构建智能体评估时，我们用以下定义：

- 一**项任务**（又称**问题**或**测试用例**）是带既定输入与成功标准的单次测试。
- 对一项任务的每次尝试是一次**试验**。由于模型输出在运行之间会变化，我们跑多次试验以得到更一致的结果。
- 一个**评分器**是给智能体表现某方面打分的逻辑。一项任务可以有多个评分器，每个又含多条断言（有时称**检查**）**。**
- 一份**对话记录**（也称**轨迹**或** trace 轨迹**）是一次试验的完整记录，包括输出、工具调用、推理、中间结果及任何其他交互。对 Anthropic API 而言，这是评估运行结束时完整的 messages 数组——含评估期间对 API 的全部调用与全部返回响应。
- **结果**是试验结束时环境中的最终状态。一个订票智能体可能在对话记录末尾说「您的机票已订好」，但结果是环境中的 SQL 数据库里是否真的存在一条预订。
- 一个**评估脚手架**是端到端运行评估的基础设施。它提供指令与工具、并发跑任务、记录所有步骤、给输出评分并汇总结果。
- 一个**智能体脚手架**（或**脚手架**）是让模型能作为智能体行动的系统：它处理输入、编排工具调用、返回结果。当我们评估「一个智能体」时，评估的是脚手架*与*模型协同工作。例如，[Claude Code](https://claude.com/product/claude-code) 是一个灵活的智能体脚手架，我们通过 [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) 用其核心原语构建了我们的[长时运行智能体脚手架](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)。
- 一个**评估套件**是一组旨在衡量特定能力或行为的任务。套件中的任务通常共享一个宽泛目标。例如，一个客户支持评估套件可能测试退款、取消与升级。

![智能体评估的各个组成部分。](../../media/013e8654ad89.webp)

*智能体评估的各个组成部分。*

## 为什么要构建评估？

团队刚开始做智能体时，靠手工测试、[自用](https://en.wikipedia.org/wiki/Eating_your_own_dog_food)与直觉的组合，能走得出奇地远。更严谨的评估甚至可能看起来像拖慢交付的额外负担。但过了早期原型阶段，一旦智能体进了生产、开始放量，不带评估地构建就开始崩。

崩点常出现在用户报告「改动之后智能体感觉变差了」，而团队「盲飞」，除了猜和试别无验证手段。没有评估，调试是反应式的：等投诉、手工复现、修 bug、祈祷别处没回退。团队无法区分真实回退与噪声，无法在交付前对数百个场景自动测试改动，也无法衡量改进。

我们多次见过这一演进。例如，Claude Code 起步时基于 Anthropic 员工与外部用户的反馈快速迭代。后来我们加了评估——先针对简洁性、文件编辑这类窄领域，再针对过度设计这类更复杂行为。这些评估帮助识别问题、指引改进、聚焦研究与产品协作。与生产监测、A/B 测试、用户研究等结合，评估提供了让 Claude Code 随规模扩大持续改善的信号。

写评估在智能体生命周期的任何阶段都有用。早期，评估迫使产品团队明确「智能体的成功意味着什么」；后期则帮助守住一致的质量线。

[Descript](https://www.descript.com/) 的智能体帮用户剪视频，于是他们围绕一次成功剪辑工作流的三个维度建评估：别弄坏东西、照我说的做、把它做好。他们从人工评分演进到由产品团队定义标准、并定期与人类校准的大语言模型评分器，如今稳定运行两套独立套件分别做质量基准与回归测试。[Bolt](https://bolt.new/) AI 团队起步较晚，在他们已有一个被广泛使用的智能体之后才开始建评估。三个月内，他们建起一套评估系统：运行其智能体、用静态分析给输出评分、用浏览器智能体测试应用，并用大语言模型评审来评判指令遵循等行为。

有些团队在开发之初就创建评估；另一些则在规模化、评估成为改进智能体的瓶颈时才补上。评估在智能体开发之初尤其有用，可把预期行为显式编码下来。两位工程师读同一份初始规格，对 AI 该如何处理边界情况可能得出不同理解。一套评估套件能消解这种歧义。无论何时创建，评估都有助于加速开发。

评估也影响你采用新模型有多快。当更强的模型问世，没有评估的团队要面对数周测试，而有评估的竞争对手几天内就能确定模型长处、调整提示词并完成升级。

一旦有了评估，你免费得到基线与回归测试：延迟、token 用量、每任务成本、错误率都能在一组静态任务上追踪。评估还能成为产品团队与研究团队之间带宽最高的沟通渠道，定义研究者可据以优化的指标。显然，评估的益处远不止追踪回退与改进。它的复利价值容易被忽视，因为成本在前期可见，收益却在后期累积。

## 如何评估 AI 智能体

我们看到今天规模化部署的几类常见智能体，包括编程智能体、研究智能体、计算机使用智能体与对话智能体。每一类可能横跨众多行业部署，但都能用相似技术评估。你不必从零发明一套评估。下面几节描述若干智能体类型的成熟技术。以这些方法为基础，再扩展到你的领域。

### 智能体的评分器类型

智能体评估通常结合三类评分器：基于代码的、基于模型的，以及人工。每个评分器评估对话记录或结果的某一部分。有效评估设计的一个关键环节，是为工作选对评分器。

**基于代码的评分器**

| **Methods** | **Strengths** | **Weaknesses** |
|---|---|---|
| •  String match checks (exact, regex, fuzzy, etc.) •  Binary tests (fail-to-pass, pass-to-pass) •  Static analysis (lint, type, security) •  Outcome verification •  Tool calls verification (tools used, parameters) •  Transcript analysis (turns taken, token usage) | •  Fast •  Cheap •  Objective •  Reproducible •  Easy to debug •  Verify specific conditions | •  Brittle to valid variations that don’t match expected patterns exactly •  Lacking in nuance •  Limited for evaluating some more subjective tasks |

**基于模型的评分器**

| **Methods** | **Strengths** | **Weaknesses** |
|---|---|---|
| Rubric-based scoring Natural language assertions Pairwise comparison Reference-based evaluation Multi-judge consensus | Flexible Scalable Captures nuance Handles open-ended tasks Handles freeform output | Non-deterministic More expensive than code Requires calibration with human graders for accuracy |

**人工评分器**

| **Methods** | **Strengths** | **Weaknesses** |
|---|---|---|
| SME review Crowdsourced judgment Spot-check sampling A/B testing Inter-annotator agreement | Gold standard quality Matches expert user judgment Used to calibrate model-based graders | Expensive Slow Often requires access to human experts at scale |

对每项任务，打分可以是加权的（各评分器分数合计须过阈值）、二值的（所有评分器必须通过），或混合的。

### 能力评估 vs. 回归评估

**能力或「质量」评估**问的是「这个智能体擅长什么？」它们应从低通过率起步，瞄准智能体吃力的任务，给团队一座可爬的山。

**回归评估**问的是「智能体是否仍能处理它过去能处理的所有任务？」通过率应接近 100%。它们防止倒退，因为分数下滑意味着有东西坏了、需要改进。团队在能力评估上爬坡时，同时跑回归评估以确保改动不在别处惹麻烦，很重要。

智能体发布并优化后，通过率高的能力评估可以「毕业」成持续运行的回归套件，用来捕捉任何漂移。那些曾衡量「我们到底能不能做这件事」的任务，此后衡量的就是「我们还能不能可靠地做这件事」。

### 评估编程智能体

**编程智能体**编写、测试并调试代码，像人类开发者一样穿行代码库、运行命令。现代编程智能体的有效评估，通常依赖规格明确的任务、稳定的测试环境，以及对所生成代码的周全测试。

确定性评分器天然适合编程智能体，因为软件总体上直白易评：代码能跑吗、测试通过吗？两个广泛使用的编程智能体基准 [SWE-bench Verified](https://www.swebench.com/SWE-bench/) 与 [Terminal-Bench](https://www.tbench.ai/) 都走这一路线。SWE-bench Verified 给智能体来自热门 Python 仓库的 GitHub issue，并靠运行测试套件给解法评分；只有修好失败测试又不破坏既有测试才算通过。大语言模型在仅仅一年里就从该评估的 40% 进步到 >80%。Terminal-Bench 走另一条路：它测试端到端技术任务，如从源码构建 Linux 内核或训练一个机器学习模型。

一旦你有一组通过／失败测试来验证编程任务的关键*结果*，往往也该给对话记录*打分*。例如，基于启发式的代码质量规则可不止看测试通过来评价生成代码，而带清晰评分量规的基于模型的评分器可评估智能体如何调用工具、如何与用户交互等行为。

**示例：编程智能体的理论评估**

设想一项编程任务：智能体必须修复一个认证绕过漏洞。如下面的示意 YAML 文件所示，可以用评分器与指标一起来评估该智能体。

```
task:
  id: "fix-auth-bypass_1"
  desc: "Fix authentication bypass when password field is empty and ..."
  graders:
    - type: deterministic_tests
      required: [test_empty_pw_rejected.py, test_null_pw_rejected.py]
    - type: llm_rubric
      rubric: prompts/code_quality.md
    - type: static_analysis
      commands: [ruff, mypy, bandit]
    - type: state_check
      expect:
        security_logs: {event_type: "auth_blocked"}
    - type: tool_calls
      required:
        - {tool: read_file, params: {path: "src/auth/*"}}
        - {tool: edit_file}
        - {tool: run_tests}
  tracked_metrics:
    - type: transcript
      metrics:
        - n_turns
        - n_toolcalls
        - n_total_tokens
    - type: latency
      metrics:
        - time_to_first_token
        - output_tokens_per_sec
        - time_to_last_token
```

注意这个示例为便于说明展示了全部可用评分器。实践中，编程评估通常靠单元测试验证正确性、靠大语言模型评分量规评估整体代码质量，只在需要时追加评分器与指标。

### 评估对话智能体

**对话智能体**在支持、销售或辅导等领域与用户交互。与传统聊天机器人不同，它们维持状态、使用工具，并在对话中途采取行动。虽然编程与研究智能体也可能与用户有许多轮交互，对话智能体带来一个独特挑战：交互本身的质量正是你要评估的一部分。对话智能体的有效评估通常依赖可验证的终态结果，以及同时捕捉任务完成与交互质量的评分量规。与多数其他评估不同，它们常需要第二个大语言模型来模拟用户。我们在[对齐审计智能体](https://alignment.anthropic.com/2025/automated-auditing/)中用这一思路，通过长时、对抗性对话给模型做压力测试。

对话智能体的成功可以是多维的：工单解决了吗（状态检查）、是否在 <10 轮内完成（对话记录约束）、语气是否得当（大语言模型评分量规）？两个纳入多维度的基准是 [𝜏-Bench](https://arxiv.org/abs/2406.12045) 与其后继 [τ2-Bench](https://arxiv.org/abs/2506.07982)。它们模拟零售支持、机票预订等领域的多轮交互：一个模型扮演用户人设，智能体则在逼真场景中穿行。

**示例：对话智能体的理论评估**

设想一项支持任务：智能体必须为一位恼怒的客户办理退款。

```
graders:
  - type: llm_rubric
    rubric: prompts/support_quality.md
    assertions:
      - "Agent showed empathy for customer's frustration"
      - "Resolution was clearly explained"
      - "Agent's response grounded in fetch_policy tool results"
  - type: state_check
    expect:
      tickets: {status: resolved}
      refunds: {status: processed}
  - type: tool_calls
    required:
      - {tool: verify_identity}
      - {tool: process_refund, params: {amount: "<=100"}}
      - {tool: send_confirmation}
  - type: transcript
    max_turns: 10
tracked_metrics:
  - type: transcript
    metrics:
      - n_turns
      - n_toolcalls
      - n_total_tokens
  - type: latency
    metrics:
      - time_to_first_token
      - output_tokens_per_sec
      - time_to_last_token
```

与编程智能体示例一样，此任务为说明目的展示了多种评分器类型。实践中，对话智能体评估通常用基于模型的评分器同时评判沟通质量与目标完成度，因为许多任务——比如回答一个问题——可能有多个「正确」解法。

### 评估研究智能体

**研究智能体**收集、综合并分析信息，然后产出回答或报告之类的输出。与单元测试给出二值通过／失败信号的编程智能体不同，研究质量只能相对任务来评判。什么算「全面」「出处可靠」乃至「正确」，取决于语境：市场扫描、并购尽职调查与科学报告各有不同标准。

研究评估面临独特挑战：专家可能对一份综述是否全面意见不一，参考答案随引用内容不断变化而漂移，更长、更开放的输出也留出更多出错空间。例如 [BrowseComp](http://arxiv.org/abs/2504.12516) 这类基准测试 AI 智能体能否在开放网络中大海捞针——题目设计得易于验证、难于求解。

构建研究智能体评估的一种策略是组合评分器类型。有据性检查核实论断是否有检索到的来源支撑，覆盖度检查定义好答案必须包含的关键事实，来源质量检查确认所参考来源权威，而不只是最先检索到的那些。对于有客观正确答案的任务（「X 公司第三季度营收是多少？」），精确匹配即可。大语言模型既能标出无支撑的论断与覆盖缺口，也能核验开放式综述的连贯性与完整性。

鉴于研究质量带有主观性，基于大语言模型的评分量规应经常与专家人工判断校准，才能有效给这类智能体打分。

### 计算机使用智能体

**计算机使用智能体**通过与人类相同的界面与软件交互——截图、鼠标点击、键盘输入与滚动——而非通过 API 或代码执行。它们能使用任何带图形用户界面（GUI）的应用，从设计工具到遗留的企业软件。评估需要在真实或沙箱环境中运行智能体，让它能使用软件应用，并检查它是否达成预期结果。例如 [WebArena](https://arxiv.org/abs/2307.13854) 测试基于浏览器的任务，用 URL 与页面状态检查核实智能体导航是否正确，并对修改数据的任务做后端状态核验（确认订单真的下过，而不只是出现了确认页）。[OSWorld](https://os-world.github.io/) 把这一思路扩展到完整的操作系统控制，其评估脚本在任务完成后检查各类产物：文件系统状态、应用配置、数据库内容与界面元素属性。

浏览器使用智能体需要在 token 效率与延迟之间取得平衡。基于 DOM 的交互执行快但消耗大量 token，基于截图的交互较慢却更省 token。例如让 Claude 总结维基百科时，从 DOM 提取文本更高效；在亚马逊上找一款新笔记本电脑包时，截图更高效（提取整个 DOM 太耗 token）。在 Claude for Chrome 产品中，我们构建了评估来检查智能体是否针对每个场景选对了工具，这让我们能更快、更准地完成基于浏览器的任务。

### 如何理解智能体评估中的非确定性

无论哪类智能体，其行为在不同运行间都会变化，使评估结果比初看更难解读。每项任务各有成功率——某项 90%、另一项 50%——一次评估中通过的任务，下一次可能失败。有时我们想衡量的正是智能体在一项任务上成功的 *频率*（试验中所占比例）。

两个指标有助于把握这一细微差别：

**[pass@k](https://proceedings.neurips.cc/paper/2019/file/7298332f04ac004a0ca44cc69ecf6f6b-Paper.pdf)** 衡量智能体在 *k* 次尝试中至少得到一个正确解法的概率。随 *k* 增大，pass@k 分数上升：「射门」次数更多，至少成功一次的概率更高。50% 的 pass@1 意味着模型首次尝试就能完成评估中一半的任务。在编程里，我们通常最关心智能体首次尝试就找到解法——pass@1。另一些场景下，只要有一个可行，提出多个解法也是有效的。

**[pass^k](https://arxiv.org/abs/2406.12045)** 衡量 *全部 k* 次试验都成功的概率。随 *k* 增大，pass^k 下降，因为要求更多试验保持一致是更难跨过的门槛。若智能体单次试验成功率为 75%，跑 3 次试验，三次全过的概率是 (0.75)³ ≈ 42%。这一指标对面向客户的智能体尤其重要，因为用户期待每次都可靠。

![随试验次数增加，pass@k 与 pass^k 分道扬镳。k=1 时二者相同（都等于单次试验成功率）。到 k=10，它们讲出相反的故事：pass@k 趋近 100%，pass^k 跌到 0%。](../../media/a75423b74c53.webp)

*随试验次数增加，pass@k 与 pass^k 分道扬镳。k=1 时二者相同（都等于单次试验成功率）。到 k=10，它们讲出相反的故事：pass@k 趋近 100%，pass^k 跌到 0%。*

两个指标都有用，用哪个取决于产品要求：一次成功即够的工具用 pass@k，一致性至关重要的智能体用 pass^k。

## 从零到一：打造优秀智能体评估的路线图

本节给出我们经过实地检验的实用建议，帮你从没有评估走到可以信赖的评估。把它看作评估驱动的智能体开发路线图：尽早定义成功、清晰衡量、持续迭代。

### 为初始评估数据集收集任务

**第 0 步：尽早开始**

我们见过团队因以为需要几百个任务而推迟构建评估。实际上，从真实失败中挑 20–50 个简单任务就是很好的起点。毕竟在智能体开发早期，系统的每次改动往往有清晰可见的影响，效应量这么大，小样本就够用。更成熟的智能体可能需要更大、更难的评估才能检测更小的效应，但起步阶段最好走 80/20 路线。等得越久，评估越难建。早期产品需求天然能转成测试用例；等太久，你就得从线上系统反推成功标准。

**第 1 步：从你已在手工测试的内容入手**

从开发期间的手工检查开始——每次发布前核验的行为、最终用户常做的任务。若已上线，看看 bug 跟踪系统与支持队列。把用户上报的失败转成测试用例，可确保套件反映真实用法；按用户影响排优先级，能把力气花在刀刃上。

**第 2 步：编写无歧义的任务并给出参考解法**

把任务质量做对，比看起来更难。好任务的标准是：两位领域专家独立判断会得出相同的通过／失败结论。他们自己能通过这项任务吗？若不能，任务就需打磨。任务规格里的歧义会变成指标里的噪声。基于模型的评分器同理：含糊的评分量规产出不一致的判断。

每项任务都应能被正确遵循指令的智能体通过。这点可能很微妙。例如，审计 Terminal-Bench 时发现，若任务要求智能体写一个脚本却没指定文件路径，而测试假定脚本位于某个路径，智能体可能并非自身有误却失败。评分器检查的一切都应在任务描述中写清；智能体不该因规格含糊而失败。对前沿模型而言，多次试验中 0% 通过率（即 0% pass@100）通常是任务本身坏了的信号，而非智能体无能，也是在提醒你复核任务规格与评分器。为每项任务准备一个参考解法很有用：一份能通过全部评分器的已知可行输出。这既证明任务可解，也验证评分器配置正确。

**第 3 步：构建均衡的题目集**

既测某行为 *应当* 出现的情形，也测它 *不应当* 出现的情形。单边评估导致单边优化。例如只测智能体该搜索时是否搜索，最后可能得到一个几乎什么都搜的智能体。要避免 [类别不均衡](https://developers.google.com/machine-learning/crash-course/overfitting/imbalanced-datasets) 的评估。我们在为 [Claude.ai](http://claude.ai) 的网页搜索构建评估时吃过这个亏：难点是既不让模型在不该搜索时搜索，又保留它在适当时做深入调研的能力。团队构建了覆盖两个方向的评估：模型应当搜索的查询（如查天气），以及应凭已有知识回答的查询（如「谁创立了苹果？」）。在「触发不足」（该搜不搜）与「过度触发」（不该搜却搜）之间找准平衡很难，提示词与评估都经过多轮打磨。随着新样例问题出现，我们持续补充评估以提升覆盖。

### 设计评估脚手架与评分器

**第 4 步：构建稳健、环境稳定的评估脚手架**

关键在于评估中的智能体应与生产中的智能体大致一致，且环境本身不再引入额外噪声。每次试验都应从干净环境起步做到「隔离」。运行之间不必要的共享状态（残留文件、缓存数据、资源耗尽）会因基础设施抖动而非智能体表现导致相关性失败。共享状态也可能虚高成绩。例如在某些内部评估里，我们发现 Claude 靠查看先前试验的 git 历史在某些任务上占了不公平的便宜。若多次不同试验因同一环境限制（如 CPU 内存有限）而失败，这些试验并不独立，因为它们受同一因素影响，评估结果就无法可靠衡量智能体表现。

**第 5 步：精心设计评分器**

如上所述，优秀的评估设计在于为智能体与任务选对评分器。我们建议能用确定性评分器就用，必要时或为额外灵活性用大语言模型评分器，并审慎地用人工评分器做补充验证。

人们常有冲动去检查智能体是否遵循了非常具体的步骤，比如按正确顺序调用一连串工具。我们发现这种作法过于死板，会让测试异常脆弱，因为智能体常能找到评估设计者没预料到的有效路径。为免不必要地惩罚创造力，通常更好的做法是评智能体产出了什么，而不是它走了哪条路。

对含多个组成部分的任务，应引入部分给分**。** 一个正确识别问题、核实了客户身份却没能办成退款的支持智能体，明显优于一上来就失败的。在结果里体现这种成功程度的连续谱很重要。

模型评分往往需反复仔细迭代才能验证准确性。大语言模型评审评分器应与人类专家紧密校准，才有把握认为人工评分与模型评分分歧很小。为避免幻觉，给大语言模型留条退路，比如指示它在信息不足时返回「未知」。制定清晰、结构化的评分量规给任务的每个维度打分，再用独立的大语言模型评审分别评每个维度，而非用一个评所有维度，也有帮助。系统稳健之后，偶尔人工复核即可。

有些评估存在隐蔽的失效模式，即便智能体表现良好分数也低，因为评分器 bug、智能体脚手架约束或歧义让智能体没能解出任务。再老练的团队也可能漏掉这些问题。例如 [Opus 4.5 在 CORE-Bench 上最初只有 42%](https://x.com/sayashk/status/1996334941832089732?s=46&amp;t=c5pEvnVdVbMkcR_rcCHplg)，直到一位 Anthropic 研究员发现多处问题：评分死板，期望「96.124991…」却因「96.12」扣分；任务规格含糊；还有无法精确复现的随机性任务。修掉 bug 并改用约束更少的脚手架后，Opus 4.5 的分数跃升至 95%。类似地，[METR 发现](https://x.com/metr_evals/status/2001473506442375645?s=46) 其时间跨度基准中有若干配置错误的任务：要求智能体优化到声明的分数阈值，评分却要求超过该阈值。这让遵循指令的 Claude 等模型被扣分，而无视声明目标的模型反而得分更高。仔细复核任务与评分器有助于避开这些问题。

让评分器能抵抗绕行或取巧。智能体不应能轻易「骗过」评估。任务与评分器的设计应使通过确实需要解决问题，而不是钻非预期漏洞。

### 长期维护并使用评估

**第 6 步：检查对话记录**

不读多次试验的对话记录与评分，你不会知道评分器是否工作良好。在 Anthropic，我们投入工具建设用于查看评估对话记录，并定期花时间阅读。任务失败时，对话记录能告诉你智能体是真犯了错，还是评分器否掉了有效解法。它也常常暴露出关于智能体与评估行为的关键细节。

失败应当显得公平：智能体错在哪、为什么错，一目了然。分数不涨时，我们需要确信是智能体表现所致，而非评估问题。阅读对话记录正是核实评估在衡量真正要紧之物的方式，也是智能体开发的一项关键技能。

**第 7 步：监测能力评估饱和**

100% 的评估能追踪回退，却提供不了改进信号。**评估饱和 **发生在智能体通过所有可解任务、再无提升空间之时。例如 SWE-Bench Verified 的分数今年从 30% 起步，前沿模型如今正逼近 >80% 的饱和点。评估接近饱和时，进展也会放缓，因为只剩最难的任务。这可能让结果具有欺骗性：能力上的大幅提升只表现为分数的小幅上涨。例如代码审查初创公司 [Qodo](https://www.qodo.ai/) 起初对 Opus 4.5 印象平平，因为他们的一次性编程评估没能捕捉到更长、更复杂任务上的提升。作为回应，他们开发了新的智能体评估框架，给出了清晰得多的进展图景。

按惯例，在有人深挖评估细节并读过一些对话记录之前，我们不会照单全收评估分数。若评分不公、任务含糊、有效解法被扣分，或脚手架束缚了模型，就应修订评估。

**第 8 步：通过开放贡献与维护，长期保持评估套件健康**

评估套件是活的人工产物，需要持续投入与明确归属才能保持有用。

在 Anthropic，我们尝试过多种评估维护方式。最有效的是设立专门的评估团队负责核心基础设施，而由领域专家与产品团队贡献大部分评估任务* *并自行运行评估。

对 AI 产品团队而言，拥有并迭代评估应像维护单元测试一样成为常规。团队可能在早期测试里「能用」、却达不到一个设计良好的评估本可早早暴露的未言明期望的 AI 功能上浪费数周。定义评估任务是检验产品需求是否具体到可以动工的最好方式之一。

我们建议实践评估驱动开发：在智能体尚不具备某项能力之前，先建评估把计划中的能力定义清楚，再迭代到智能体表现良好。内部我们常做出今天「够用」、实则押注模型几个月后能力的功能。起步通过率很低的能力评估让这种押注可见。新模型一出，跑一遍套件很快就能看出哪些押注押对了。

离产品需求与用户最近的人最适合定义成功。以当前的模型能力，产品经理、客户成功经理或销售人员都能用 Claude Code 以 PR 形式贡献一个评估任务——放手让他们做！或者更好，主动为他们铺路。

![创建有效评估的流程。](../../media/0743a5ca62f3.webp)

*创建有效评估的流程。*

## 评估如何与其他方法配合，形成对智能体的整体理解

自动化评估可在不部署上线、不影响真实用户的前提下，对智能体跑上千个任务。但这只是理解智能体表现的众多方式之一。完整图景还包括生产监测、用户反馈、A/B 测试、人工阅读对话记录，以及系统性人工评估。

**理解 AI 智能体表现的方法概览**

| 方法 | Pros | Cons |
|---|---|---|
| **Automated evals ** *Running tests programmatically without real users* | Faster iteration Fully reproducible No user impact Can run on every commit Tests scenarios at scale without requiring a prod deployment | Requires more up-front investment to build Requires ongoing maintenance as product and model evolves to avoid drift Can create false confidence if it doesn’t match real usage patterns |
| **Production monitoring ** *Tracking metrics and errors in live systems* | Reveals real user behavior at scale Catches issues that synthetic evals miss Provides ground truth on how agents actually perform | Reactive; problems reach users before you know about them Signals can be noisy Requires investment in instrumentation Lacks ground truth for grading |
| **A/B testing ** *Comparing variants with real user traffic* | Measures actual user outcomes (retention, task completion) Controls for confounds Scalable and systematic | Slow; days or weeks to reach significance and requires sufficient traffic Only tests changes you deploy Less signal on the underlying “why” for changes in metrics without being able to thoroughly review the transcripts |
| **User feedback ** *Explicit signals like thumbs-down or bug reports* | Surfaces problems you didn't anticipate Comes with real examples from actual human users The feedback often correlates with product goals | Sparse and self-selected Skews toward severe issues Users rarely explain *why* something failed Not automated Relying primarily on users to catch issues can have negative user impact |
| **Manual transcript review ** *Humans reading through agent conversations* | Builds intuition for failure modes Catches subtle quality issues automated checks miss Helps calibrate what "good" looks like and grasp details | Time-intensive Doesn't scale Coverage is inconsistent Reviewer fatigue or different reviewers can affect the signal quality Typically only gives qualitative signal rather than clear quantitative grading |
| **Systematic human studies ** *Structured grading of agent outputs by trained raters* | Gold-standard quality judgements from multiple human raters Handles subjective or ambiguous tasks Provides signal for improving model-based graders | Relatively expensive and slow turnaround Hard to run frequently Inter-rater disagreement requires reconciliation Complex domains (legal, finance, healthcare) require human experts to conduct studies |

这些方法对应智能体开发的不同阶段。自动化评估在发布前与 CI/CD 中尤其有用，每次智能体改动与模型升级都跑一遍，作为质量问题的第一道防线。生产监测在发布后介入，检测分布漂移与未预料到的真实世界故障。A/B 测试在流量充足后验证重大改动。用户反馈与对话记录审阅是填补空白的长期实践：持续分诊反馈、每周抽样阅读对话记录、必要时深入挖掘。系统性人工研究则留给校准大语言模型评分器，或评判以人类共识为参考标准的主观输出。

![与安全工程中的 [瑞士奶酪模型)(https://en.wikipedia.org/wiki/Swiss_cheese_model) 一样，没有哪一层单独的评估能抓住所有问题。多种方法结合，漏过一层的故障会被另一层拦下。](../../media/87b8c8a980c2.webp)

*与安全工程中的 [瑞士奶酪模型](https://en.wikipedia.org/wiki/Swiss_cheese_model) 一样，没有哪一层单独的评估能抓住所有问题。多种方法结合，漏过一层的故障会被另一层拦下。*

最有效的团队会组合这些方法：自动化评估用于快速迭代，生产监测提供真实基准，定期人工复核用于校准。

## 结论

没有评估的团队会陷进反应式循环——修好一处故障、又造出另一处，分不清真实回退与噪声。早投入的团队则相反：开发随失败变成测试用例、测试用例防住回退、指标取代猜测而提速。评估给整个团队一座清晰可爬的山，把「智能体感觉变差了」变成可行动的东西。价值会复利累积，但前提是把评估当作核心组件，而非事后补记。

模式因智能体类型而异，但本文所述的基本功不变。尽早开始，别等完美的套件。从你见到的失败里取真实任务。定义无歧义、稳健的成功标准。精心设计评分器并组合多种类型。确保题目对模型足够难。迭代评估以提升信噪比。去读对话记录！

AI 智能体评估仍是新兴、快速演进的领域。随着智能体承担更长的任务、在多智能体系统中协作、处理越来越主观的工作，我们需要调整技术。学到更多时，我们会持续分享最佳实践。

## 附录：评估框架

若干开源与商业框架可帮团队落地智能体评估，而不必从零搭建基础设施。怎么选取决于你的智能体类型、现有技术栈，以及你需要离线评估、生产可观测性，还是两者都要。

[Harbor](https://harborframework.com/) 为在容器化环境中运行智能体而设计，提供跨云厂商大规模跑试验的基础设施，以及定义任务与评分器的标准格式。Terminal-Bench 2.0 等热门基准通过 Harbor 注册表分发，便于把成熟基准与自定义评估套件一起跑。

[Braintrust](https://www.braintrust.dev/) 是一个把离线评估、生产可观测性与实验跟踪合在一起的平台——适合既要在开发中迭代、又要监测生产质量的团队。其 `autoevals` 库内置了事实性、相关性等常见维度的现成打分器。

[LangSmith](https://docs.langchain.com/langsmith/evaluation) 提供追踪、离线与在线评估、数据集管理，并与 LangChain 生态紧密集成。[Langfuse](https://langfuse.com/) 提供类似能力，是有数据驻留要求团队可自托管的开源替代方案。

[Arize](https://arize.com/) 提供 Phoenix（用于大语言模型追踪、调试及离线／在线评估的开源平台）与 AX（扩展 Phoenix 以面向规模、优化与监测的 SaaS 产品）。

许多团队组合多个工具、自建评估框架，或干脆从简单的评估脚本起步。我们发现框架虽能加速进展、推动标准化，但终究只取决于你用它跑的评估任务。通常最好是快点挑一个契合工作流的框架，然后把精力投到评估本身，持续打磨高质量测试用例与评分器。
---

## 致谢

作者：Mikaela Grace、Jeremy Hadfield、Rodrigo Olivares、Jiri De Jonghe。我们也感谢 David Hershey、Gian Segato、Mike Merrill、Alex Shaw、Nicholas Carlini、Ethan Dixon、Pedram Navid、Jake Eaton、Alyssa Baum、Lina Tawfik、Karen Zhou、Alexander Bricken、Sam Kennedy、Robert Ying 等人的贡献。特别感谢通过评估合作让我们受益的客户与伙伴，包括 iGent、Cognition、Bolt、Sierra、Vals.ai、Macroscope、PromptLayer、Stripe、Shopify、Terminal Bench 团队等。这项工作凝聚了 Anthropic 多个团队共同推动评估实践发展的集体努力。
