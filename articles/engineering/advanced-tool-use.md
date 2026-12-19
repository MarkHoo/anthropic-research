---
title: "在 Claude 开发者平台推出高级工具使用"
lang: zh
source: "https://www.anthropic.com/research/advanced-tool-use"
published: 2025-11-24
updated: 2026-10-18T21:26:47Z
categories: ["engineering"]
tags: ["Tool use", "Claude Developer Platform", "Context engineering", "Agents", "Model Context Protocol"]
---

# 在 Claude 开发者平台推出高级工具使用

> 发布时间：2025-11-24 ｜ 分类：工程

**摘要：** 我们新增了三项 beta 功能，让 Claude 能动态发现、学习并调用工具。下面介绍它们的工作方式。

> 原文：[https://www.anthropic.com/research/advanced-tool-use](https://www.anthropic.com/research/advanced-tool-use)

AI 智能体的未来，是模型能无缝穿梭于成百上千个工具之间：一个 IDE 助手要整合 git 操作、文件处理、包管理器、测试框架和部署流水线；一个运营协调器要同时接通 Slack、GitHub、Google Drive、Jira、公司数据库和几十个 MCP 服务器。

要[构建有效的智能体](https://www.anthropic.com/research/building-effective-agents)，就得让它们能使用不受限的工具库，而不能事先把每个定义都塞进上下文。我们关于[用 MCP 做代码执行](https://www.anthropic.com/engineering/code-execution-with-mcp)的博文曾讨论过，工具结果与定义有时在智能体读到请求之前就耗掉 5 万以上 token。智能体应当按需发现和加载工具，只保留与当前任务相关的内容。

智能体还需要能从代码里调用工具。用自然语言调用工具时，每次调用都要走一整轮推理，中间结果无论有用与否都堆积在上下文里。代码天生适合表达编排逻辑，如循环、条件判断和数据变换。智能体需要有灵活度，能按手头任务在代码执行与推理之间做选择。

智能体还需要从示例中学到正确的工具用法，而不只是靠 schema 定义。JSON schema 定义的是结构上什么合法，却无法表达使用模式：什么时候该带可选参数、哪些组合才合理、你的 API 期待什么约定。

今天，我们发布三项让这成为可能的特性：

- <b>Tool Search Tool，</b>让 Claude 借助搜索工具访问上千个工具，而不占用它的上下文窗口
- <b>Programmatic Tool Calling</b>，让 Claude 在代码执行环境中调用工具，减少对模型上下文窗口的占用
- <b>Tool Use Examples</b>，为演示如何有效使用某个工具提供通用标准

在内部测试中，这些特性帮我们做出了常规工具使用模式根本做不出来的东西。例如，<b> </b><b>[Claude for Excel](https://www.claude.com/claude-for-excel)</b><b> </b>用 Programmatic Tool Calling 读写数千行的电子表格，却不会把模型的上下文窗口撑爆。

基于我们的经验，我们相信这些特性为「用 Claude 能造出什么」打开了新的可能。

[视频](https://www.youtube.com/watch?v=2MJDdzSXL74)

## Tool Search Tool

### 挑战

MCP 工具定义提供了重要上下文，但接入的服务器越多，这些 token 就越可观。设想一个五服务器的配置：

- GitHub：35 个工具（约 26K token）
- Slack：11 个工具（约 21K token）
- Sentry：5 个工具（约 3K token）
- Grafana：5 个工具（约 3K token）
- Splunk：2 个工具（约 2K token）

这就是 58 个工具，在对话还没开始就吃掉约 55K token。再加 Jira 之类的服务器（单它就用约 17K token），很快就逼近 100K+ token 的开销。在 Anthropic，我们见过优化前工具定义耗掉 134K token。

但 token 成本不是唯一问题。最常见的失败是选错工具、填错参数，尤其当工具名字相近，比如 `notification-send-user` 与 `notification-send-channel`。

### 我们的方案

Tool Search Tool 不预先加载全部工具定义，而是按需发现工具。Claude 只看到当前任务真正需要的工具。

![相比 Claude 传统方式的 122,800 token，Tool Search Tool 保留了 191,300 token 的上下文。](../../media/e22480cd6785.webp)

<em>相比 Claude 传统方式的 122,800 token，Tool Search Tool 保留了 191,300 token 的上下文。</em>

传统方式：

- 预先加载全部工具定义（50+ MCP 工具约 72K token）
- 对话历史与系统提示争夺剩余空间
- 任何工作开始前的上下文总消耗：约 77K token

使用 Tool Search Tool：

- 只预先加载 Tool Search Tool（约 500 token）
- 按需发现所需工具（3-5 个相关工具，约 3K token）
- 上下文总消耗：约 8.7K token，保留 95% 的上下文窗口

这相当于 token 用量减少 85%，同时仍能访问完整工具库。内部测试显示，在大型工具库下做 MCP 评估时准确率显著提升。启用 Tool Search Tool 后，Opus 4 从 49% 提升到 74%，Opus 4.5 从 79.5% 提升到 88.1%。

### Tool Search Tool 如何工作

Tool Search Tool 让 Claude 动态发现工具，而不必预先加载全部定义。你把全部工具定义交给 API，但用 `defer_loading: true` 标记工具，使其可按需发现。被延迟的工具起初不会载入 Claude 的上下文。Claude 只看到 Tool Search Tool 本身，加上任何带 `defer_loading: false` 的工具（你最关键、最常用的那些）。

当 Claude 需要特定能力时，它会搜索相关工具。Tool Search Tool 返回匹配工具的引用，再在 Claude 的上下文中展开为完整定义。

例如，若 Claude 需要与 GitHub 交互，它搜索「github」，于是只有 `github.createPullRequest` 和 `github.listIssues` 被加载，而不是 Slack、Jira、Google Drive 里另外 50 多个工具。

这样，Claude 既能访问完整工具库，又只需为实际用得上的工具付 token 成本。

<b>提示缓存说明： </b>Tool Search Tool 不会破坏提示缓存，因为延迟加载的工具被完全排除在初始提示之外。它们只在 Claude 搜索之后才加入上下文，所以系统提示与核心工具定义仍可缓存。

<b>实现：</b>

```
{
  "tools": [
    // Include a tool search tool (regex, BM25, or custom)
    {"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"},

    // Mark tools for on-demand discovery
    {
      "name": "github.createPullRequest",
      "description": "Create a pull request",
      "input_schema": {...},
      "defer_loading": true
    }
    // ... hundreds more deferred tools with defer_loading: true
  ]
}

```

对 MCP 服务器，你可以延迟加载整个服务器，同时保持特定高频工具处于加载状态：

```
{
  "type": "mcp_toolset",
  "mcp_server_name": "google-drive",
  "default_config": {"defer_loading": true}, # defer loading the entire server
  "configs": {
    "search_files": {
"defer_loading": false
    }  // Keep most used tool loaded
  }
}
```

Claude 开发者平台开箱提供基于正则和基于 BM25 的搜索工具，你也可以用嵌入或其他策略实现自定义搜索工具。

### 何时使用 Tool Search Tool

像任何架构决策一样，启用 Tool Search Tool 涉及取舍。该特性在工具调用前多了一步搜索，因此只有当上下文节省与准确率提升超过额外延迟时，回报才最大。

<b>适用场景：</b>

- 工具定义消耗 >10K token
- 遇到工具选择准确率问题
- 构建接入多个服务器的 MCP 系统
- 可用工具在 10 个以上

<b>收益较小时：</b>

- 工具库很小（<10 个工具）
- 每次会话都会频繁用到全部工具
- 工具定义本身很精简

## Programmatic Tool Calling

### 挑战

随着工作流变复杂，传统工具调用产生两个根本问题：

- <b>中间结果污染上下文</b>：当 Claude 分析一个 10MB 日志文件找错误模式时，整个文件都会进入上下文窗口，哪怕它只需要一份错误频率汇总。跨多张表取客户数据时，每条记录都堆进上下文，不论是否相关。这些中间结果吃掉大量 token 预算，甚至可能把重要信息完全挤出上下文窗口。
- <b>推理开销与手工综合</b>：每次工具调用都要走一整轮模型推理。收到结果后，Claude 还得「用眼睛估」数据、提取相关信息、琢磨各部分如何拼合、再决定下一步做什么，全部通过自然语言处理完成。五步工具工作流意味着五轮推理，外加 Claude 解析每个结果、比较数值、综合结论。既慢又容易出错。

### 我们的方案

Programmatic Tool Calling 让 Claude 用代码编排工具，而不是一次次 API 往返。Claude 不再逐个请求工具、把每个结果送回上下文，而是写一段代码调用多个工具、处理它们的输出，并控制哪些信息真正进入上下文窗口。

Claude 擅长写代码；让它用 Python 表达编排逻辑，而不是靠自然语言调用工具，你会得到更可靠、更精确的控制流。循环、条件、数据变换和错误处理都显式写在代码里，而不是隐含在 Claude 的推理中。

#### 示例：预算合规检查

考虑一个常见业务任务：「哪些团队成员超出了第三季度差旅预算？」

你有三个可用工具：

- `get_team_members(department)` - 返回团队成员列表，含 ID 与职级
- `get_expenses(user_id, quarter)` - 返回某用户的费用明细项
- `get_budget_by_level(level)` - 返回某职级的预算上限

<b>传统做法</b>：

- 取团队成员 → 20 人
- 逐人取其 Q3 费用 → 20 次工具调用，每次返回 50-100 条明细（机票、酒店、餐饮、收据）
- 按职级取预算上限
- 全部进入 Claude 的上下文：2,000+ 条费用明细（50 KB+）
- Claude 手工累加每人费用、查其预算、把费用与上限比较
- 更多轮模型往返，上下文消耗显著

<b>使用 Programmatic Tool Calling</b>：

不再让每个工具结果返回给 Claude，Claude 写一段 Python 脚本编排整个工作流。脚本在 Code Execution 工具（一个沙箱环境）里运行，需要你的工具给出结果时暂停。你通过 API 返回工具结果后，它们由脚本处理，而非被模型消费。脚本继续执行，Claude 只看到最终输出。

![Programmatic Tool Calling 让 Claude 用代码而非一次次 API 往返来编排工具，从而支持并行执行工具。](../../media/2a7fbd9f80ca.webp)

<em>Programmatic Tool Calling 让 Claude 用代码而非一次次 API 往返来编排工具，从而支持并行执行工具。</em>

下面是预算合规任务中 Claude 编排代码的样子：

```
team = await get_team_members("engineering")

# Fetch budgets for each unique level
levels = list(set(m["level"] for m in team))
budget_results = await asyncio.gather(*[
    get_budget_by_level(level) for level in levels
])

# Create a lookup dictionary: {"junior": budget1, "senior": budget2, ...}
budgets = {level: budget for level, budget in zip(levels, budget_results)}

# Fetch all expenses in parallel
expenses = await asyncio.gather(*[
    get_expenses(m["id"], "Q3") for m in team
])

# Find employees who exceeded their travel budget
exceeded = []
for member, exp in zip(team, expenses):
    budget = budgets[member["level"]]
    total = sum(e["amount"] for e in exp)
    if total > budget["travel_limit"]:
        exceeded.append({
            "name": member["name"],
            "spent": total,
            "limit": budget["travel_limit"]
        })

print(json.dumps(exceeded))
```

Claude 的上下文只收到最终结果：超出预算的两三个人。2,000+ 条明细、中间求和和预算查询都不影响 Claude 的上下文，消耗从 200KB 原始费用数据降到仅 1KB 结果。

效率收益相当可观：

- <b>节省 token</b>：把中间结果挡在 Claude 上下文之外，PTC 大幅降低 token 消耗。在复杂研究任务上，平均用量从 43,588 降到 27,297 token，减少 37%。
- <b>降低延迟</b>：每次 API 往返都要模型推理（几百毫秒到几秒）。当 Claude 在单个代码块里编排 20 多次工具调用时，就省掉了 19 次以上的推理。API 处理工具执行，不必每次回到模型。
- <b>提升准确率</b>：写出显式编排逻辑后，Claude 比在自然语言里同时摆弄多个工具结果时出错更少。内部知识检索从 25.6% 提升到 28.5%；[GIA 基准](https://arxiv.org/abs/2311.12983)从 46.5% 提升到 51.2%。

生产工作流里有杂乱的数据、条件逻辑，以及需要规模化的操作。Programmatic Tool Calling 让 Claude 以编程方式处理这种复杂性，同时把注意力放在可行动的结果上，而非原始数据处理。

### Programmatic Tool Calling 如何工作

#### 1. 把工具标记为可从代码调用

在 tools 里加入 code_execution，并设置 allowed_callers 让工具选择加入程序化执行：

```
{
  "tools": [
    {
      "type": "code_execution_20250825",
      "name": "code_execution"
    },
    {
      "name": "get_team_members",
      "description": "Get all members of a department...",
      "input_schema": {...},
      "allowed_callers": ["code_execution_20250825"] # opt-in to programmatic tool calling
    },
    {
      "name": "get_expenses",
 	...
    },
    {
      "name": "get_budget_by_level",
	...
    }
  ]
}
```

API 会把这些工具定义转换成 Claude 可调用的 Python 函数。

#### 2. Claude 编写编排代码

不再逐个请求工具，Claude 生成 Python 代码：

```
{
  "type": "server_tool_use",
  "id": "srvtoolu_abc",
  "name": "code_execution",
  "input": {
    "code": "team = get_team_members('engineering')\n..." # the code example above
  }
}
```

#### 3. 工具执行不触及 Claude 的上下文

当代码调用 get_expenses() 时，你会收到一个带 caller 字段的工具请求：

```
{
  "type": "tool_use",
  "id": "toolu_xyz",
  "name": "get_expenses",
  "input": {"user_id": "emp_123", "quarter": "Q3"},
  "caller": {
    "type": "code_execution_20250825",
    "tool_id": "srvtoolu_abc"
  }
}
```

你提供结果，它在 Code Execution 环境中被处理，而不是进入 Claude 的上下文。代码里每次工具调用都会重复这个请求-响应循环。

#### 4. 只有最终输出进入上下文

代码运行结束时，只有代码的结果返回给 Claude：

```
{
  "type": "code_execution_tool_result",
  "tool_use_id": "srvtoolu_abc",
  "content": {
    "stdout": "[{\"name\": \"Alice\", \"spent\": 12500, \"limit\": 10000}...]"
  }
}
```

这就是 Claude 看到的全部，而不是途中处理的 2000+ 条费用明细。

### 何时使用 Programmatic Tool Calling

Programmatic Tool Calling 会给工作流加一步代码执行。当节省的 token、改善的延迟和提升的准确率足够可观时，这点额外开销才划得来。

<b>收益最大时：</b>

- 处理大数据集，只需要聚合值或摘要
- 运行含三个及以上相互依赖工具调用的多步工作流
- 在 Claude 看到之前对工具结果做过滤、排序或变换
- 处理中间数据不该影响 Claude 推理的任务
- 跨大量条目做并行操作（例如检查 50 个端点）

<b>收益较小时：</b>

- 做简单的单工具调用
- 处理 Claude 应当看到并推理全部中间结果的任务
- 响应很小的快速查询

## Tool Use Examples

### 挑战

JSON Schema 擅长定义结构，类型、必填字段、允许的枚举，却无法表达使用模式：什么时候带可选参数、哪些组合合理、你的 API 期待什么约定。

考虑一个工单 API：

```
{
  "name": "create_ticket",
  "input_schema": {
    "properties": {
      "title": {"type": "string"},
      "priority": {"enum": ["low", "medium", "high", "critical"]},
      "labels": {"type": "array", "items": {"type": "string"}},
      "reporter": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "name": {"type": "string"},
          "contact": {
            "type": "object",
            "properties": {
              "email": {"type": "string"},
              "phone": {"type": "string"}
            }
          }
        }
      },
      "due_date": {"type": "string"},
      "escalation": {
        "type": "object",
        "properties": {
          "level": {"type": "integer"},
          "notify_manager": {"type": "boolean"},
          "sla_hours": {"type": "integer"}
        }
      }
    },
    "required": ["title"]
  }
}
```

schema 定义了什么合法，却留下几个关键问题没回答：

- <b>格式含糊： </b>`due_date` 该用「2024-11-06」、「Nov 6, 2024」还是「2024-11-06T00:00:00Z」？
- <b>ID 约定： </b>`reporter.id` 是 UUID、「USR-12345」，还是干脆「12345」？
- <b>嵌套结构用法： </b>Claude 什么时候该填 `reporter.contact`？
- <b>参数关联： </b>`escalation.level` 和 `escalation.sla_hours` 与优先级是什么关系？

这些含糊会导致格式错误的工具调用和不一致的参数使用。

### 我们的方案

Tool Use Examples 让你直接在工具定义里给出示例调用。不单靠 schema，而是向 Claude 展示具体的使用模式：

```
{
    "name": "create_ticket",
    "input_schema": { /* same schema as above */ },
    "input_examples": [
      {
        "title": "Login page returns 500 error",
        "priority": "critical",
        "labels": ["bug", "authentication", "production"],
        "reporter": {
          "id": "USR-12345",
          "name": "Jane Smith",
          "contact": {
            "email": "jane@acme.com",
            "phone": "+1-555-0123"
          }
        },
        "due_date": "2024-11-06",
        "escalation": {
          "level": 2,
          "notify_manager": true,
          "sla_hours": 4
        }
      },
      {
        "title": "Add dark mode support",
        "labels": ["feature-request", "ui"],
        "reporter": {
          "id": "USR-67890",
          "name": "Alex Chen"
        }
      },
      {
        "title": "Update API documentation"
      }
    ]
  }
```

从这三个例子里，Claude 学到：

- <b>格式约定</b>：日期用 YYYY-MM-DD，用户 ID 遵循 USR-XXXXX，标签用 kebab-case
- <b>嵌套结构模式</b>：如何构造 reporter 对象及其嵌套的 contact 对象
- <b>可选参数关联</b>：严重 bug 带完整联系信息加升级处理与紧凑 SLA；功能请求有 reporter 但无 contact/升级；内部任务只有标题

在我们自己的内部测试中，工具使用示例把复杂参数处理的准确率从 72% 提升到 90%。

### 何时使用 Tool Use Examples

Tool Use Examples 会给工具定义增加 token，因此只有当准确率提升超过额外成本时最划算。

<b>收益最大时：</b>

- 复杂的嵌套结构，合法 JSON 并不等于用法正确
- 可选参数很多、且「何时带上」很讲究的工具
- 带有 schema 未涵盖的领域约定的 API
- 相近工具，用示例澄清该用哪一个（例如 `create_ticket` 与 `create_incident`）

<b>收益较小时：</b>

- 用法一目了然的简单单参数工具
- Claude 已经理解的 URL、邮箱等标准格式
- 更适合由 JSON Schema 约束处理的校验问题

## 最佳实践

构建会在真实世界里采取行动的智能体，意味着要同时应对规模、复杂度和精确性。这三项特性协同解决工具使用工作流中不同的瓶颈。下面是如何有效组合它们。

### 有策略地叠加特性

并非每个智能体在给定任务上都需要用满三项特性。从你最大的瓶颈入手：

- 工具定义造成上下文膨胀 → Tool Search Tool
- 大型中间结果污染上下文 → Programmatic Tool Calling
- 参数错误与格式错误的调用 → Tool Use Examples

这种聚焦的做法让你直击限制智能体表现的具体约束，而不是一上来就堆复杂度。

随后按需叠加其他特性。它们是互补的：Tool Search Tool 确保找对工具，Programmatic Tool Calling 确保高效执行，Tool Use Examples 确保调用正确。

### 配置 Tool Search Tool 以改善发现

工具搜索按名称和描述匹配，因此清晰、描述到位的定义能提升发现准确率。

```
// Good
{
    "name": "search_customer_orders",
    "description": "Search for customer orders by date range, status, or total amount. Returns order details including items, shipping, and payment info."
}

// Bad
{
    "name": "query_db_orders",
    "description": "Execute order query"
}
```

加上系统提示指引，让 Claude 知道有哪些东西可用：

```
You have access to tools for Slack messaging, Google Drive file management, 
Jira ticket tracking, and GitHub repository operations. Use the tool search 
to find specific capabilities.
```

把最常用的三到五个工具保持常驻加载，其余延迟加载。这既让常见操作即时可用，又对其余一切按需发现。

### 配置 Programmatic Tool Calling 以正确执行

由于 Claude 会写代码解析工具输出，请把返回格式写清楚。这能帮 Claude 写出正确的解析逻辑：

```
{
    "name": "get_orders",
    "description": "Retrieve orders for a customer.
Returns:
    List of order objects, each containing:
    - id (str): Order identifier
    - total (float): Order total in USD
    - status (str): One of 'pending', 'shipped', 'delivered'
    - items (list): Array of {sku, quantity, price}
    - created_at (str): ISO 8601 timestamp"
}
```

下面列出适合程序化编排、值得选择加入的工具：

- 可并行运行的工具（互不依赖的操作）
- 可安全重试的操作（幂等）

### 配置 Tool Use Examples 以提升参数准确率

打磨示例，让行为边界清晰：

- 用真实数据（真实城市名、合理价格，别用「string」或「value」）
- 展示变化：最小化、部分、完整指定三种模式
- 保持精简：每个工具 1-5 个示例
- 聚焦含糊处（只在 schema 看不出正确用法时才加示例）

## 开始使用

这些特性以 beta 形式提供。启用方式是加上 beta header 并附上你需要的工具：

```
client.beta.messages.create(
    betas=["advanced-tool-use-2025-11-20"],
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    tools=[
        {"type": "tool_search_tool_regex_20251119", "name": "tool_search_tool_regex"},
        {"type": "code_execution_20250825", "name": "code_execution"},
        # Your tools with defer_loading, allowed_callers, and input_examples
    ]
)
```

详细的 API 文档与 SDK 示例见：

- [文](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)[档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)与 Tool Search Tool 的 [cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/tool_search_with_embeddings.ipynb)
- [文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling)与 Programmatic Tool Calling 的 [cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/programmatic_tool_calling_ptc.ipynb)
- [Tool Use Examples 文档](https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use#providing-tool-use-examples)

这些特性把工具使用从简单的函数调用推向智能编排。随着智能体承接横跨几十个工具与大型数据集的更复杂工作流，动态发现、高效执行和可靠调用会成为基础能力。

我们期待看到你们造出的东西。
---

## 致谢

作者 Bin Wu，Adam Jones、Artur Renault、Henry Tay、Jake Noble、Noah Picard、Sam Jiang 及 Claude 开发者平台团队亦有贡献。这项工作建立在 Chris Gorgolewski、Daniel Jiang、Jeremy Fox 和 Mike Lambert 的基础研究之上。我们也从整个 AI 生态中汲取灵感，包括 [Joel Pobar 的 LLMVM](https://github.com/9600dev/llmvm)、[Cloudflare 的 Code Mode](https://blog.cloudflare.com/code-mode/) 和 [Code Execution as MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)。特别感谢 Andy Schumeister、Hamish Kerr、Keir Bradwell、Matt Bleifer 和 Molly Vorwerck 的支持。
