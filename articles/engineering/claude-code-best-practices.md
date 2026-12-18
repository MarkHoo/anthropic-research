---
title: "Claude Code：智能体编程的最佳实践"
lang: zh
source: "https://www.anthropic.com/research/claude-code-best-practices"
published: 2025-04-18
updated: 2026-10-29T17:35:57Z
categories: ["engineering"]
tags: ["Claude Code", "Coding", "Agents", "Context engineering", "Tool use"]
---

# Claude Code：智能体编程的最佳实践

> 发布时间：2025-04-18 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/claude-code-best-practices](https://www.anthropic.com/research/claude-code-best-practices)

**Claude Code 最佳实践已迁移至文档**（2026-01-26）

本博客文章不再维护。欲获取最新的 Claude Code 最佳实践，请参阅官方文档（https://code.claude.com/docs/en/best-practices），它会随 Claude Code 演进而持续更新。

---

我们近期[发布了 Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet)，一款用于智能体编程的命令行工具。Claude Code 作为研究项目开发，为 Anthropic 的工程师与研究者提供了一种更原生的方式，把 Claude 融入自己的编程工作流。

Claude Code 有意做得底层且不带既定主张，提供接近裸模型访问的能力，不强制特定工作流。这一设计理念造就了一个灵活、可定制、可脚本化且安全的强力工具。虽然强大，这种灵活性对刚接触智能体编程工具的工程师构成了学习曲线——至少在他们摸索出自己的最佳实践之前是如此。

本文列出若干已被证明有效的通用模式，既适用于 Anthropic 内部团队，也适用于在各种代码库、语言与环境中用 Claude Code 的外部工程师。这份清单没有哪一条是一成不变或普遍适用的；请把这些建议当作起点。我们鼓励你动手实验，找到最适合自己的做法！

*想要更详细的信息？我们的完整文档见 **[claude.ai/code](https://claude.ai/code)* *涵盖本文提到的所有功能，并提供更多示例、实现细节与进阶技巧。*

## 1. 定制你的环境

Claude Code 是一款会自动把上下文拉进提示词的智能体编程助手。这种上下文收集会消耗时间与 token，但你可以通过调整环境来优化它。

### a. 创建 `CLAUDE.md` 文件

`CLAUDE.md` 是一个特殊文件，Claude 在开始对话时会自动把它拉进上下文。这使它成为记录以下内容的理想位置：

- 常用 bash 命令
- 核心文件与工具函数
- 代码风格规范
- 测试说明
- 仓库使用约定（例如分支命名、合并还是变基等）
- 开发环境搭建（例如 pyenv 用法、哪些编译器可用）
- 项目特有的任何意外行为或警告
- 其他你希望 Claude 记住的信息

`CLAUDE.md` 文件没有规定格式。我们建议保持简洁、便于人阅读。例如：

```
# Bash commands
- npm run build: Build the project
- npm run typecheck: Run the typechecker

# Code style
- Use ES modules (import/export) syntax, not CommonJS (require)
- Destructure imports when possible (eg. import { foo } from 'bar')

# Workflow
- Be sure to typecheck when you’re done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance
```

你可以把 `CLAUDE.md` 文件放在几处位置：

- **你的仓库根目录**，或你运行 `claude` 的任何位置（最常见用法）。把它命名为 `CLAUDE.md` 并纳入 git，以便跨会话、与团队共享（推荐）；或者命名为 `CLAUDE.local.md` 并 `.gitignore` 它
- **你运行 `claude` 所在目录的任何父目录**。这对单体仓库最有用：你可能从 `root/foo` 运行 `claude`，并在 `root/CLAUDE.md` 和 `root/foo/CLAUDE.md` 中都放有 `CLAUDE.md` 文件。这两处都会被自动拉进上下文
- **你运行 `claude` 所在目录的任何子目录**。这与上面相反，此时 Claude 会在你处理子目录中的文件时按需拉入 `CLAUDE.md` 文件
- **你的主目录**（`~/.claude/CLAUDE.md`），这会对所有 *claude* 会话生效

当你运行 `/init` 命令时，Claude 会自动为你生成一个 `CLAUDE.md`。

### b. 打磨你的 `CLAUDE.md` 文件

你的 `CLAUDE.md` 文件会成为 Claude 提示词的一部分，所以应当像对待任何高频提示词那样反复打磨。一个常见错误是加入大量内容却不迭代检验其效果。花时间实验，弄清什么能带来最好的指令遵循。

你可以手动往 `CLAUDE.md` 里加内容，或按 `#` 键给 Claude 一条指令，它会自动把该指令并入相应的 `CLAUDE.md`。许多工程师在编码时频繁使用 `#` 记录命令、文件与风格规范，并把 `CLAUDE.md` 改动一并提交，让团队成员也受益。

在 Anthropic，我们偶尔会把 `CLAUDE.md` 文件过一遍 [提示词改进器](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-improver)，也常调整指令（例如加上「IMPORTANT」或「YOU MUST」以示强调）来提升遵循度。

![Claude Code tool allowlist](../../media/914799d7ce7c.webp)

### c. 管理 Claude 的允许工具清单

默认情况下，Claude Code 对任何可能改动你系统的动作都会请求许可：写文件、许多 bash 命令、MCP 工具等等。我们刻意用这种保守设计来把安全放在首位。你可以定制允许清单，放行自己确认安全的额外工具，或放行易于撤销的潜在风险工具（例如文件编辑、`git commit`）。

管理允许工具有四种方式：

- **在会话中被询问时选择「始终允许」**。
- **在启动 Claude Code 后使用***** *****`/permissions`***** *****命令**在允许清单中添加或移除工具。例如，你可以加 `Edit` 以始终允许文件编辑，加 `Bash(git commit:*)` 以允许 git 提交，或加 `mcp__puppeteer__puppeteer_navigate` 以允许用 Puppeteer MCP 服务器导航。
- **手动编辑**你的 `.claude/settings.json` 或 `~/.claude.json`（我们建议把前者纳入版本控制，以便与团队共享）*。*
- **使用****` --allowedTools`****命令行标志**做会话级权限设置。

### d. 如果使用 GitHub，安装 gh CLI

Claude 知道如何用 `gh` CLI 与 GitHub 交互，以创建 issue、发起拉取请求、阅读评论等等。即便没装 `gh`，Claude 仍可用 GitHub API 或 MCP 服务器（如果你装了的话）。

## 2. 给 Claude 更多工具

Claude 可以访问你的 shell 环境，你可以像为自己那样为它积累一套趁手的脚本与函数。它也能通过 MCP 与 REST API 借助更复杂的工具。

### a. 把 Claude 与 bash 工具配合使用

Claude Code 继承你的 bash 环境，因而能访问你所有的工具。虽然 Claude 认识 unix 工具、`gh` 这类常见实用程序，但如果没有说明，它不会知道你自定义的 bash 工具：

1. 把工具名称连同用法示例告诉 Claude
1. 让 Claude 运行* *`--help`* *查看工具文档
1. 在 `CLAUDE.md` 中记录常用工具

### b. 把 Claude 与 MCP 配合使用

Claude Code 同时充当 MCP 服务器与客户端。作为客户端，它可连接任意数量的 MCP 服务器，通过三种方式访问其工具：

- **项目配置中**（在该目录下运行 Claude Code 时可用）
- **全局配置中 **（所有项目可用）
- **在纳入版本控制的 ****`.mcp.json`**** 文件中**（任何在你的代码库上工作的人都能用）。例如，你可以把 Puppeteer 与 Sentry 服务器加进 `.mcp.json`，这样每位在你仓库上工作的工程师都能开箱即用。

使用 MCP 时，带上 `--mcp-debug` 标志启动 Claude 也有助于定位配置问题。

### c. 使用自定义斜杠命令

对于重复工作流——调试循环、日志分析等——把提示词模板存成 `.claude/commands` 文件夹中的 Markdown 文件。当你输入 `/` 时，它们会出现在斜杠命令菜单里。你可以把这些命令纳入 git，供团队其余成员使用。

自定义斜杠命令可以包含特殊关键字 `$$ARGUMENTS`，用于从命令调用中传入参数。

例如，下面是一条可用于自动拉取并修复 Github issue 的斜杠命令：

```
Please analyze and fix the GitHub issue: $ARGUMENTS.

Follow these steps:

1. Use `gh issue view` to get the issue details
2. Understand the problem described in the issue
3. Search the codebase for relevant files
4. Implement the necessary changes to fix the issue
5. Write and run tests to verify the fix
6. Ensure code passes linting and type checking
7. Create a descriptive commit message
8. Push and create a PR

Remember to use the GitHub CLI (`gh`) for all GitHub-related tasks.
```

把上述内容放进 `.claude/commands/fix-github-issue.md`，它就在 Claude Code 中成为 `/project:fix-github-issue` 命令。之后你便可以用 `/project:fix-github-issue 1234` 让 Claude 修复第 1234 号 issue。类似地，你也可以把自己的个人命令加进* *`~/.claude/commands` 文件夹，让它们在所有会话中都可用。

## 3. 尝试常见工作流

Claude Code 不强加特定工作流，让你按自己的意愿灵活使用。在这份灵活性所留出的空间里，我们的用户社区已涌现出若干有效使用 Claude Code 的成功模式：

### a. 探索、规划、编码、提交

这一通用工作流适合许多问题：

1. **让 Claude 阅读相关文件、图片或 URL**，既可以给大致指向（「读一下处理日志的那个文件」），也可以给具体文件名（「读 logging.py」），但明确告诉它暂时不要写任何代码。
  1. 这是工作流中应当考虑大量使用子智能体的环节，复杂问题尤其如此。让 Claude 用子智能体去核实细节或调查它可能有的特定疑问，尤其是在对话或任务早期，往往能保住上下文余量，效率损失也不大。
1. **让 Claude 为如何处理某个具体问题制定计划**。我们建议用「think」一词触发扩展思考模式，给 Claude 额外计算时间以更透彻地评估备选方案。这些特定短语在系统中直接映射到逐级递增的思考预算：「think」 < 「think hard」 < 「think harder」 < 「ultrathink」。每一级都为 Claude 分配逐步更多的思考预算。
  1. 若这一步的结果看起来合理，你可以让 Claude 把计划写成文档或 GitHub issue，这样一旦（第 3 步的）实现不合你意，就能回到这个节点。
1. **让 Claude 用代码实现其方案**。这里也适合要求它在实现各块方案时，明确核验自身方案的合理性。
1. **让 Claude 提交结果并发起拉取请求**。如果相关，这时也适合让 Claude 更新 README 或变更日志，说明它刚做了什么。

第 1、2 步至关重要——少了它们，Claude 往往直接跳去编码解题。有时这确实是你想要的，但对那些需要前期深入思考的问题，先让 Claude 调研并规划，会显著提升表现。

### b. 写测试、提交；写代码、迭代、提交

对那些易用单元、集成或端到端测试验证的改动，这是 Anthropic 内部很受青睐的工作流。有了智能体编程，测试驱动开发（TDD）变得更加强大：

1. **让 Claude 根据预期输入／输出对写测试**。明确说明你在做测试驱动开发，好让它避免创建模拟实现，即便是针对代码库中尚不存在的功能。
1. **让 Claude 运行测试并确认它们失败**。此时明确告诉它不要写任何实现代码，通常很有帮助。
1. **在你满意后让 Claude 提交测试**。
1. **让 Claude 写出能通过测试的代码**，并指示它不要修改测试。告诉 Claude 一直做到所有测试通过。通常要迭代几轮：Claude 写代码、跑测试、调整代码、再跑测试。
  1. 在这一阶段，让它用独立子智能体核验实现没有过拟合测试，会有帮助
1. **在你对改动满意后让 Claude 提交代码**。

当有一个清晰的可迭代目标时，Claude 表现最好——一张视觉稿、一个测试用例，或另一类输出。通过提供测试之类的预期输出，Claude 可以做出改动、评估结果、逐步改进直至成功。

### c. 写代码、截图结果、迭代

与测试工作流类似，你也可以给 Claude 提供视觉目标：

1. **给 Claude 一个截取浏览器截图的办法**（例如用 [Puppeteer MCP 服务器](https://github.com/modelcontextprotocol/servers/tree/c19925b8f0f2815ad72b08d2368f0007c86eb8e6/src/puppeteer)、[iOS 模拟器 MCP 服务器](https://github.com/joshuayoes/ios-simulator-mcp)，或手动把截图复制粘贴给 Claude）。
1. **给 Claude 一张视觉稿**，方式是复制粘贴或拖入一张图片，或把图片文件路径给它。
1. **让 Claude 用代码实现设计**，对结果截图，并不断迭代直到结果与设计稿吻合。
1. **在你满意后让 Claude 提交**。

和人类一样，Claude 的输出往往会随迭代显著改善。第一版也许已经不错，但迭代 2 到 3 次后通常看起来会好得多。给 Claude 能看见自身输出的工具，效果最佳。

![Safe yolo mode](../../media/8c57d4cc91ea.webp)

### d. 安全的放手模式

你也可以不监督 Claude，用 `claude --dangerously-skip-permissions` 跳过所有权限检查，让 Claude 不受打断地一直工作到完成。这对修复 lint 错误、生成样板代码之类的工作流很合适。

让 Claude 运行任意命令是有风险的，可能导致数据丢失、系统损坏，甚至数据外泄（例如经由提示注入攻击）。为把这些风险降到最低，请在无互联网访问的容器中使用 `--dangerously-skip-permissions`。你可以参照这份基于 Docker Dev Containers 的[参考实现](https://github.com/anthropics/claude-code/tree/main/.devcontainer)。

### e. 代码库问答

初上手一个新代码库时，用 Claude Code 来学习和探索。 你可以像结对编程时问项目里另一位工程师那样，向 Claude 提出同类问题。Claude 会以智能体方式搜索代码库，回答诸如以下的一般性问题：

- 日志是怎么工作的？
- 我该怎么新增一个 API 端点？
- `foo.rs` 第 134 行的 `async move { ... }` 是做什么的？
- `CustomerOnboardingFlowImpl` 处理了哪些边界情况？
- 为什么第 333 行调用的是 `foo()` 而不是 `bar()`？
- `baz.py` 第 334 行在 Java 里的等价写法是什么？

在 Anthropic，这样使用 Claude Code 已成为我们的核心入职工作流，显著缩短了上手时间，也减轻了其他工程师的负担。不需要什么特殊提示词！直接提问，Claude 就会探索代码去找答案。

![Use Claude to interact with git](../../media/a8dcb62d2fdb.webp)

### f. 用 Claude 操作 git

Claude 能有效处理许多 git 操作。Anthropic 不少工程师 90% 以上的 *git* 交互都交给 Claude：

- **检索 *****git***** 历史**，回答诸如「v1.2.3 里进了哪些改动？」「这个特定功能归谁负责？」「这个 API 为什么这样设计？」之类的问题。明确提示 Claude 去翻 git 历史来回答这类查询会有帮助。
- **撰写提交信息**。** **Claude 会自动查看你的改动与近期历史，写出兼顾相关上下文的信息
- **处理复杂的 git 操作**，如还原文件、解决变基冲突、比较与嫁接补丁

### g. 用 Claude 与 GitHub 交互

Claude Code 能打理许多 GitHub 交互：

- **创建拉取请求**：Claude 理解「pr」这个简写，会基于 diff 与周边上下文生成恰当的提交信息。
- **对简单的代码评审意见做一次性处理**：只要让它修复 PR 上的评论（可选地给更具体的指令），完成后推回 PR 分支。
- **修复失败的构建**或 linter 警告
- **归类与分诊未关闭的 issue**，让 Claude 遍历开放的 GitHub issue

这省去了记住 `gh` 命令行语法的必要，同时把例行任务自动化。

### h. 用 Claude 处理 Jupyter notebook

Anthropic 的研究者与数据科学家用 Claude Code 读写 Jupyter notebook。Claude 能解读包括图片在内的输出，为探索与交互数据提供了快捷途径。没有硬性要求的提示词或工作流，但我们推荐的一种做法是：在 VS Code 里把 Claude Code 和一个 `.ipynb` 文件并排打开。

你也可以让 Claude 在把 Jupyter notebook 展示给同事之前，清理或美化它。明确告诉它让 notebook 或其数据可视化「美观悦目」，往往有助于提醒它：优化的目标是人的观看体验。

## 4. 优化你的工作流

以下建议适用于所有工作流：

### a. 指令要具体

指令越具体，Claude Code 的成功率越高，首次尝试时尤其明显。一开始就给出清晰方向，可减少后续纠偏的需要。

例如：

| Poor | Good |
|---|---|
| add tests for foo.py | write a new test case for foo.py, covering the edge case where the user is logged out. avoid mocks |
| why does ExecutionFactory have such a weird api? | look through ExecutionFactory's git history and summarize how its api came to be |
| add a calendar widget | look at how existing widgets are implemented on the home page to understand the patterns and specifically how code and interfaces are separated out. HotDogWidget.php is a good example to start with. then, follow the pattern to implement a new calendar widget that lets the user select a month and paginate forwards/backwards to pick a year. Build from scratch without libraries other than the ones already used in the rest of the codebase. |

Claude 能推断意图，但它读不了心。具体化能带来与预期更好的对齐。

![Give Claude images](../../media/6e4c97872965.webp)

### b. 给 Claude 图片

Claude 擅长通过几种方式处理图片与图表：

- **粘贴截图 **（技巧：在 macOS 上按 *cmd+ctrl+shift+4* 截图到剪贴板，再按* ctrl+v* 粘贴。注意这不是 mac 上通常用来粘贴的 cmd+v，且远程环境下不生效。）
- **把图片直接拖放**进提示词输入框
- **提供图片**的文件路径

这在把设计稿当作 UI 开发的参照、以及用可视化图表做分析与调试时尤其有用。即便不往上下文里加视觉材料，明确告诉 Claude 结果的视觉观感有多重要，也仍然有帮助。

![Mention files you want Claude to look at or work on](../../media/6b61ecd71952.webp)

### c. 点明你希望 Claude 查看或处理的文件

用 tab 补全快速引用仓库中任意位置的文件或文件夹，帮 Claude 找到或更新正确的资源。

![Give Claude URLs](../../media/f192efcded62.webp)

### d. 给 Claude URL

把具体 URL 连同提示词一起粘贴，让 Claude 抓取并阅读。为避免相同域名（如 docs.foo.com）反复弹出权限询问，用* *`/permissions` 把域名加入允许清单。

### e. 尽早、频繁地纠偏

虽然自动接受模式（shift+tab 切换）能让 Claude 自主工作，但通常做个主动协作者、引导 Claude 的做法，会得到更好的结果。最理想的是在开头把任务向 Claude 讲透，不过你也可以在任意时刻纠偏。

这四种工具有助于纠偏：

- **让 Claude 在编码前先制定计划**。明确告诉它在你确认计划可行之前不要写代码。
- **按 Escape 打断**Claude 的任何阶段（思考、工具调用、文件编辑），保留上下文，好让你重定向或补充指令。
- **连按两次 Escape 跳回历史**，编辑此前某条提示词，探索不同方向。你可以反复编辑提示词直到拿到想要的结果。
- **让 Claude 撤销改动**，常与第 2 项配合，换一条思路。

尽管 Claude Code 偶尔能一次就把问题解得完美，使用这些纠偏工具通常能更快得到更好的方案。

### f. 用 `/clear` 让上下文保持聚焦

在长会话中，Claude 的上下文窗口可能被无关的对话、文件内容与命令填满。这会降低表现，有时还会分散 Claude 的注意力。在任务之间频繁使用 `/clear` 命令重置上下文窗口。

### g. 对复杂工作流使用清单与草稿本

对步骤繁多或要求穷尽解决的大任务——如代码迁移、修复大量 lint 错误、运行复杂构建脚本——让 Claude 用一个 Markdown 文件（甚至一个 GitHub issue！）当清单和工作草稿本，可以提升表现：

例如，要修复大量 lint 问题，你可以这样做：

1. **让 Claude 运行 lint 命令**，把由此产生的全部错误（含文件名与行号）写进一份 Markdown 清单
1. **指示 Claude 逐条处理**，修复并核验后再勾选，转向下一条

### h. 把数据传给 Claude

有几种把数据交给 Claude 的方法：

- **直接复制粘贴**进提示词（最常见做法）
- **用管道送进 Claude Code**（例如 `cat foo.txt | claude`），对日志、CSV 与大数据特别有用
- **让 Claude 拉数据**，通过 bash 命令、MCP 工具或自定义斜杠命令
- **让 Claude 读文件**或抓取 URL（对图片同样有效）

多数会话会组合使用这些方式。例如，你可以先用管道送进一个日志文件，再让 Claude 用某个工具拉入额外上下文来调试这些日志。

## 5. 用无头模式自动化你的基础设施

Claude Code 面向 CI、pre-commit 钩子、构建脚本与自动化等非交互场景提供了[无头模式](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#automate-ci-and-infra-workflows)。用 `-p` 标志配合一条提示词即可启用无头模式，`--output-format stream-json` 则用于流式 JSON 输出。

注意无头模式不会在会话之间持续生效，每个会话都得重新触发。

### a. 用 Claude 做 issue 分诊

无头模式可以驱动由 GitHub 事件触发的自动化，例如仓库里新建 issue 时。举例来说，公开的 [Claude Code 仓库](https://github.com/anthropics/claude-code/blob/main/.github/actions/claude-issue-triage-action/action.yml)就用 Claude 在新 issue 进来时查看并打上合适标签。

### b. 把 Claude 当作 linter

Claude Code 能提供[主观代码评审](https://github.com/anthropics/claude-code-action/blob/main/action.yml)，超出传统 lint 工具能发现的范围，识别错别字、过时注释、误导性的函数或变量名等问题。

## 6. 用多 Claude 工作流再上一层

除了单独使用，最强大的一些应用涉及并行运行多个 Claude 实例：

### a. 让一个 Claude 写代码，用另一个 Claude 核验

一个简单却有效的做法是：让一个 Claude 写代码，另一个审阅或测试它。与多位工程师协作类似，有时把上下文分开是有益的：

1. 用 Claude 写代码
1. 运行 `/clear`，或在另一个终端里启动第二个 Claude
1. 让第二个 Claude 审阅第一个 Claude 的成果
1. 再启动一个 Claude（或再次 `/clear`）来同时读代码和评审反馈
1. 让这个 Claude 依据反馈修改代码

测试也可以照此办理：让一个 Claude 写测试，再让另一个 Claude 写出能让测试通过的代码。你甚至可以让不同 Claude 实例互相通信——给它们各自独立的工作草稿本，并指明各自该往哪个本子写、从哪个本子读。

这种分工往往比让单个 Claude 包办一切得到更好的结果。

### b. 准备仓库的多份检出

与其等 Claude 做完每一步，Anthropic 不少工程师的做法是：

1. **在不同文件夹里建 3 到 4 份 git 检出**
1. **在各自的终端标签页打开每个文件夹**
1. **在每个文件夹里启动 Claude**，各给不同任务
1. **轮流查看**进度，批准或拒绝权限请求

### c. 使用 git worktree

这一做法在多个相互独立的任务上尤为出彩，是多份检出之外更轻量的替代。git worktree 允许你把同一仓库的多个分支检出到不同目录。每个 worktree 有自己独立文件的工作目录，同时共享同一份 Git 历史与 reflog。

使用 git worktree，你可以在项目不同部分同时运行多个 Claude 会话，各自专注于独立任务。例如，可以让一个 Claude 重构你的认证系统，同时另一个构建一个完全无关的数据可视化组件。由于任务不重叠，每个 Claude 都能全速工作，无需等待对方改动，也不必处理合并冲突：

1. **创建 worktree**：`git worktree add ../project-feature-a feature-a`
1. **在每个 worktree 中启动 Claude**：`cd ../project-feature-a && claude`
1. **按需创建更多 worktree**（在新终端标签页重复第 1、2 步）

几点提示：

- 使用一致的命名约定
- 每个 worktree 保留一个终端标签页
- 如果你在 Mac 上用 iTerm2，可[设置通知](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#notification-setup)，在 Claude 需要关注时收到提醒
- 为不同 worktree 使用独立的 IDE 窗口
- 完成后清理：`git worktree remove ../project-feature-a`

### d. 用无头模式搭配自定义框架

`claude -p`（无头模式）在利用内置工具与系统提示词的同时，把 Claude Code 以编程方式集成进更大的工作流。使用无头模式有两种主要模式：

1. **扇出**处理大规模迁移或分析（例如分析数百份日志中的情绪，或分析数千个 CSV）：

1. 让 Claude 写脚本生成任务清单。例如，生成一份需要从框架 A 迁移到框架 B 的 2000 个文件的清单。
1. 遍历任务，为每项以编程方式调用 Claude，给它一项任务和一组可用工具。例如：`claude -p “migrate foo.py from React to Vue. When you are done, you MUST return the string OK if you succeeded, or FAIL if the task failed.” --allowedTools Edit Bash(git commit:*)`
1. 把脚本多跑几遍，打磨提示词以得到想要的结果。

2. **流水线化**把 Claude 集成进现有数据／处理管线：

1. 调用 `claude -p “<your prompt>” --json | your_command`，其中 `your_command` 是你处理管线的下一步
1. 就这样！JSON 输出（可选）有助于提供结构，便于自动化处理。

对上述两类用例，用 `--verbose` 标志调试 Claude 调用会很有帮助。我们一般建议在生产环境中关掉详细模式，让输出更干净。

你有哪些使用 Claude Code 的技巧与最佳实践？标记 @AnthropicAI，让我们看到你在做什么！
---

## 致谢

作者 Boris Cherny。本文汲取了更广泛的 Claude Code 用户社区的最佳实践，他们富有创意的做法与工作流持续给我们启发。特别感谢 Daisy Hollman、Ashwin Bhat、Cat Wu、Sid Bidasaria、Cal Rueb、N.T.A.、Barry Zhang、Drew Hodun 以及许多其他 Anthropic 工程师，他们在 Claude Code 上的宝贵洞见与实践经验帮助形成了这些建议。
