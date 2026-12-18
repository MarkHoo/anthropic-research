---
title: "Claude Code：代理式编码的最佳实践"
lang: zh
source: "https://www.anthropic.com/research/claude-code-best-practices"
published: 2025-04-18
updated: 2026-10-29T17:35:57Z
categories: ["engineering"]
tags: ["Claude Code", "Coding", "Agents", "Context engineering", "Tool use"]
---

# Claude Code：代理式编码的最佳实践

> 发布时间：2025-04-18 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/claude-code-best-practices](https://www.anthropic.com/research/claude-code-best-practices)

**Claude Code最佳实践已移至文档中**（2026-01-26）

此博客文章不再维护。如需了解最新的Claude Code最佳实践，请参考官方文档（https://code.claude.com/docs/en/best-practices），该文档会随着Claude Code的发展而更新。

---

我们最近发布了[Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet)，这是一个用于代理式编码的命令行工具。作为一项研究项目开发的Claude Code，为Anthropic工程师和研究人员提供了一种更自然的方式将Claude集成到他们的编码工作流程中。

Claude Code 故意采用低级别且不带偏见的方式，提供接近原始模型的访问，而不强制执行特定的工作流程。这种设计理念创建了一个灵活、可定制、可编写脚本且安全的电动工具。虽然功能强大，但这种灵活性为刚接触代理编码工具的工程师提供了一个学习曲线——至少在他们开发自己的最佳实践之前是这样。

这篇文章概述了已被证明有效的一般模式，对于 Anthropic 的内部团队和在各种代码库、语言和环境中使用 Claude Code 的外部工程师来说都是有效的。此列表中的任何内容都不是一成不变的，也不是普遍适用的；将这些建议视为起点。我们鼓励您尝试并找到最适合您的方法！

*想要更详细的信息吗？我们的全面文档位于**[claude.ai/code](https://claude.ai/code)*，*涵盖了本文中提到的所有功能，并提供额外的示例、实现细节和高级技术。*

## 1. 自定义您的设置

Claude Code 是一个代理式编码助手，能够自动将上下文信息纳入提示中。这种上下文收集过程会消耗时间和代币，但可以通过环境调整来优化它。

### a. 创建`CLAUDE.md`文件

`CLAUDE.md`是一种特殊文件，当启动对话时，Claude会自动将其纳入上下文中。因此，它非常适合用于记录文档。

- 常见的bash命令
- 核心文件和实用函数
- 代码风格指南
- 测试说明
- 仓库礼仪（例如分支命名、合并与重基等）
- 开发者环境设置（例如使用 pyenv，哪些编译器可用）
- 项目特有的任何意外行为或警告
- 您希望Claude记住的其他信息

`CLAUDE.md` 文件没有格式要求。我们建议保持它们简洁且易于阅读。例如：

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

您可以将 `CLAUDE.md` 文件放置在多个位置：

- **您的存储库的根目录**，或者您运行 `claude` 的位置（最常见的用法）。将其命名为 `CLAUDE.md` 并将其签入 git，以便您可以在会话之间以及与您的团队共享它（推荐），或者将其命名为 `CLAUDE.local.md` 和 `.gitignore`
- **运行 `claude` 的目录的任何父目录**。这对于 monorepos 最有用，您可以从 `root/foo` 运行 `claude`，并且在 `root/CLAUDE.md` 和 `root/foo/CLAUDE.md` 中都有 `CLAUDE.md` 文件。这两个都将被自动拉入上下文
- **运行 `claude` 的目录的任何子目录**。这与上面的情况相反，在这种情况下，当您处理子目录中的文件时，Claude 将按需拉取 `CLAUDE.md` 文件
- **你的主文件夹** (`~/.claude/CLAUDE.md`)，它适用于你所有的*claude*会话

当你运行`/init`命令时，Claude会自动为你生成`CLAUDE.md`。

### b. 调整你的`CLAUDE.md`文件

你的`CLAUDE.md`文件成为Claude提示词的一部分，因此应该像处理常用的提示词一样进行优化。常见的错误是添加大量内容而不对其效果进行迭代。花时间尝试不同的方法，以找出能带来最佳模型响应的最佳指令方式。

你可以手动向`CLAUDE.md`中添加内容，或者按下`#`键，向Claude下达指令，它会自动将其纳入相关的`CLAUDE.md`中。许多工程师在编码时经常使用`#`来记录命令、文件和风格指南，然后将`CLAUDE.md`更改包含在提交中，以便团队成员也能受益。

在 Anthropic，我们偶尔会通过[提示改进器](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-improver)运行 `CLAUDE.md` 文件，并经常调整说明（例如用“重要”或“你必须”强调）以提高依从性。

![Claude Code tool allowlist](../../media/914799d7ce7c.webp)

### c.管理Claude允许使用的工具列表

默认情况下，Claude Code 请求任何可能修改系统的操作的权限：文件写入、许多 bash 命令、MCP 工具等。我们采用这种刻意保守的方法来设计 Claude Code，以优先考虑安全性。您可以自定义白名单以允许您已知安全的其他工具，或允许易于撤消的潜在不安全工具（例如文件编辑，`git commit`）。

有四种方法可以管理允许的工具：

- **在会话期间出现提示时选择“始终允许”**。
- 在启动 Claude Code 后，**使用**********`/permissions`**********命令**来添加或移除工具到允许列表中。例如，你可以添加 `Edit`以始终允许文件编辑，`Bash(git commit:*)`以允许 git 提交，或者`mcp__puppeteer__puppeteer_navigate`以允许使用 Puppeteer MCP 服务器进行导航。
- **手动编辑**你的 `.claude/settings.json` 或 `~/.claude.json`（我们建议将前者提交到源代码控制中以便与团队共享）。*。*
- **使用****` --allowedTools`****CLI标志**以获得会话特定的权限。

### d. 如果使用 GitHub，请安装 gh CLI 工具

Claude知道如何使用`gh` CLI与GitHub进行交互，以创建问题、打开拉取请求、阅读评论等。即使没有安装`gh`，Claude仍然可以使用GitHub API或MCP服务器（如果你已经安装了它）。

## 2. 给Claude更多工具

Claude可以访问你的shell环境，你可以像为自己开发一样为它编写便捷的脚本和函数集。它还可以通过MCP和REST API利用更复杂的工具。

### a. 使用Claude与bash工具结合使用

Claude Code继承你的bash环境，能够访问所有工具。虽然Claude了解常见的工具如Unix工具和`gh`，但如果没有说明，它不会知道你的自定义bash工具：

1. 通过使用示例告诉Claude工具名称
1. 让Claude运行* *`--help`* *以查看工具文档
1. 在`CLAUDE.md`中记录常用的工具

### b. 使用Claude与MCP结合使用

Claude Code同时充当MCP服务器和客户端。作为客户端，它可以以三种方式连接到任意数量的MCP服务器来访问其工具：

- **在项目配置中**（当在该目录运行Claude Code时可用）
- **在全局配置中**（所有项目均适用）
- **在已登记****`.mcp.json`****文件中**（任何在您的代码库中工作的人都可以使用）。例如，您可以将 Puppeteer 和 Sentry 服务器添加到您的`.mcp.json`中，这样所有在您的代码库上工作的工程师都可以直接使用这些工具。

在使用 MCP 时，使用`--mcp-debug`标志启动 Claude 也有助于识别配置问题。

### c. 使用自定义斜杠命令

对于重复的工作流程——如调试循环、日志分析等——将提示模板存储在`.claude/commands`文件夹中的 Markdown 文件中。当您输入`/`时，这些模板可以通过斜杠命令菜单使用。您可以将这些命令提交到 git 中，以便让团队其他成员也能使用。

自定义斜杠命令可以包含特殊关键字`$$ARGUMENTS`，以在命令调用时传递参数。

例如，这里有一个斜杠命令，您可以使用它来自动拉取并修复 GitHub 问题：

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

将以上内容放入`.claude/commands/fix-github-issue.md`，即可在Claude Code中作为`/project:fix-github-issue`命令使用。例如，您可以使用 `/project:fix-github-issue 1234` 让 Claude 修复问题 #1234。同样，您可以将自己的个人命令添加到* *`~/.claude/commands` 文件夹中，以获取您希望在所有会话中可用的命令。

## 3.尝试常见的工作流程

Claude Code 没有强加特定的工作流程，让您可以灵活地按照自己的意愿使用它。在这种灵活性提供的空间内，我们的用户社区中出现了几种有效使用 Claude Code 的成功模式：

### a.探索、计划、编码、提交

这种多功能的工作流程可以解决许多问题：

1. **要求 Claude 读取相关文件、图像或 URL**，提供一般指针（“读取处理日志记录的文件”）或特定文件名（“读取logging.py”），但明确告诉它暂时不要编写任何代码。
  1. 这是工作流程的一部分，您应该考虑大力使用子代理，尤其是对于复杂的问题。告诉 Claude 使用子代理来验证细节或调查可能存在的特定问题，尤其是在对话或任务的早期，往往会保留上下文可用性，而不会在效率损失方面产生太大的负面影响。
1. **让Claude制定一个如何解决特定问题的计划**。我们建议使用“思考”一词来触发扩展思维模式，这为Claude提供了额外的计算时间来更彻底地评估替代方案。这些特定短语直接映射到系统中不断增加的思维预算水平：“思考”<“认真思考”<“更加努力思考”<“超思考”。每个级别都会分配逐渐更多的思考预算供Claude使用。
  1. 如果此步骤的结果看起来合理，您可以让 Claude 创建一个文档或 GitHub 问题及其计划，以便在实施（步骤 3）不是您想要的情况时您可以重置到此位置。
1. **要求 Claude 用代码实现其解决方案**。这也是要求它在实现解决方案的各个部分时明确验证其解决方案的合理性的好地方。
1. **要求 Claude 提交结果并创建拉取请求**。如果相关的话，这也是让 Claude 更新任何自述文件或变更日志并解释其刚刚所做的事情的好时机。

步骤#1-#2 至关重要——如果没有这些步骤，Claude 往往会直接跳到编写解决方案。虽然有时这就是您想要的，但要求 Claude 首先进行研究和计划可以显着提高需要预先进行更深入思考的问题的性能。

### b.编写测试，提交；编码、迭代、提交

这是一种符合人类本质偏好的工作流程，适用于那些可以通过单元测试、集成测试或端到端测试轻松验证的变更。在代理编码模式下，测试驱动开发（TDD）变得更加高效有力。

1. **让Claude根据预期的输入/输出对编写测试**。明确说明您正在进行测试驱动开发，这样就不会创建模拟实现，即使是对代码库中尚未存在的功能也是如此。
1. **让Claude运行测试并确认它们失败**。明确告知它在当前阶段不要编写任何实现代码通常很有帮助。
1. 当您对测试满意时，**让Claude执行测试**。
1. **要求 Claude 编写通过测试的代码**，指示它不要修改测试。告诉Claude继续前进，直到所有测试通过。 Claude 通常需要几次迭代来编写代码、运行测试、调整代码并再次运行测试。
  1. 在这个阶段，可以要求它与独立的子代理一起验证实施是否过度适合测试
1. **一旦您对更改感到满意，请 Claude 提交代码**。

当 Claude 有明确的迭代目标（视觉模拟、测试用例或其他类型的输出）时，它会表现最佳。通过提供测试等预期输出，Claude可以做出改变、评估结果并逐步改进，直到成功。

### c.编写代码，截图结果，迭代

与测试工作流程类似，您可以为 Claude 提供视觉目标：

1. **为 Claude 提供一种获取浏览器屏幕截图的方法**（例如，使用 [Puppeteer MCP 服务器](https://github.com/modelcontextprotocol/servers/tree/c19925b8f0f2815ad72b08d2368f0007c86eb8e6/src/puppeteer)，[iOS 模拟器 MCP 服务器](https://github.com/joshuayoes/ios-simulator-mcp)，或手动将屏幕截图复制/粘贴到 Claude 中）。
1. **通过复制/粘贴或拖放图像，或为 Claude 提供图像文件路径，为 Claude 提供视觉模拟**。
1. **要求 Claude 在代码中实现设计**，截取结果的屏幕截图，然后进行迭代，直到其结果与模拟匹配。
1. **当您满意时请Claude承诺**。

与人类一样，Claude的输出往往会随着迭代而显着提高。虽然第一个版本可能不错，但经过​​ 2-3 次迭代后，它通常看起来会好得多。为 Claude 提供工具以查看其输出以获得最佳结果。

![Safe yolo mode](../../media/8c57d4cc91ea.webp)

### d.安全的YOLO模式

不用监督Claude，你可以使用`claude --dangerously-skip-permissions`绕过所有权限检查，让Claude不间断地工作直到完成。这对于修复 lint 错误或生成样板代码等工作流程非常有效。

让 Claude 运行任意命令是有风险的，可能会导致数据丢失、系统损坏，甚至数据泄露（例如，通过提示注入攻击）。为了最大限度地降低这些风险，请在无法访问互联网的容器中使用`--dangerously-skip-permissions`。您可以使用 Docker Dev Containers 遵循此[参考实现](https://github.com/anthropics/claude-code/tree/main/.devcontainer)。

### e.代码库问答

加入新的代码库时，请使用 Claude Code 进行学习和探索。  在结对编程时，您可以向 Claude 提出与该项目的其他工程师相同的问题。 Claude 可以自动搜索代码库来回答一般问题，例如：

- 日志记录如何工作？
- 我如何创建新的API端点？
- 在 `foo.rs`的第134行中 `async move { ... }`起到了什么作用？
- `CustomerOnboardingFlowImpl` 处理哪些边缘情况？
- 为什么在第333行将 `foo()` 称为 `bar()`？
- 在 Java 中，`baz.py` 第 334 行相当于什么？

在Anthropic，以这种方式使用Claude Code已成为我们的核心入职流程，显著缩短了新人适应时间，并减少了其他工程师的工作负担。不需要特殊的提示！只需提出问题，Claude就会浏览代码以寻找答案。

![Use Claude to interact with git](../../media/a8dcb62d2fdb.webp)

### f. 使用 Claude 与 git 进行交互

Claude能够有效地处理许多git操作。许多Anthropic工程师在*git*交互中使用了Claude，占比高达90%以上：

- **搜索*****git*****历史记录**以回答诸如“哪些更改被纳入了v1.2.3版本？”、“谁拥有这个特定功能？”或“为什么这个API是这样设计的？”这样的问题。明确提示Claude查看git历史记录来回答这些查询会很有帮助。
- **编写提交消息**。****Claude会自动查看你的更改和最新历史记录，根据所有相关上下文生成合适的提交消息。
- **处理复杂的git操作**，如回退文件、解决重新组合冲突以及比较和合并补丁。

### g. 使用Claude与GitHub交互。

Claude Code可以管理多种GitHub互动：

- **创建拉取请求**：Claude理解缩写“pr”，会根据差异和上下文生成适当的提交消息。
- **对简单的代码审查评论实施一次性解决方案**：只需告诉它修复 PR 上的评论（可选地，给它更具体的说明），并在完成后推回到 PR 分支。
- **修复失败的构建**或 linter 警告
- **通过要求 Claude 循环处理未解决的 GitHub 问题来对未解决的问题进行分类和分类**

这使得在自动化日常任务时无需记住 `gh` 命令行语法。

### h.使用 Claude 处理 Jupyter 笔记本

Anthropic 的研究人员和数据科学家使用 Claude Code 来读写 Jupyter 笔记本。 Claude 可以解释输出（包括图像），提供一种快速的方式来探索数据并与数据交互。没有必需的提示或工作流程，但我们建议的工作流程是在 VS Code 中并排打开 Claude Code 和 `.ipynb` 文件。

您还可以要求 Claude 清理或改进您的 Jupyter 笔记本，然后再将其展示给同事。具体告诉它让笔记本或其数据可视化“美观”往往有助于提醒它它正在针对人类观看体验进行优化。

## 4. 优化您的工作流程

以下建议适用于所有工作流程：

### a.请在您的说明中具体说明

通过更具体的说明，Claude Code 的成功率显着提高，尤其是在第一次尝试时。预先给出明确的指示可以减少事后修正方向的需要。

例如：

| 可怜 | 好 |
|---|---|
| 为 foo.py 添加测试 | 为 foo.py 编写一个新的测试用例，涵盖用户注销的边缘情况。避免嘲笑 |
| 为什么 ExecutionFactory 有这么奇怪的 api？ | 查看 ExecutionFactory 的 git 历史并总结其 api 是如何形成的 |
| 添加日历小部件 | 看看主页上现有的小部件是如何实现的，以便理解这些模式以及代码和界面是如何分离的。HotDogWidget.php是一个很好的起点。然后，按照相同模式实现一个新的日历小部件，用户可以选择月份，并向前/向后翻页选择年份。不使用代码库中的其他库，从零开始构建。 |

Claude可以推断出意图，但它不能读取思想。具体性有助于更好地符合预期。

![Give Claude images](../../media/6e4c97872965.webp)

### b. 给Claude提供图片

Claude通过多种方法在处理图片和图表方面表现出色：

- **粘贴屏幕截图**（专业提示：在macOS上按*cmd+ctrl+shift+4*将屏幕截图复制到剪贴板，然后按*ctrl+v*粘贴。请注意，这不是通常在mac上使用的cmd+v，也无法远程使用。）
- **拖放**图片直接到提示输入中
- **提供图像的文件路径**

当使用设计模拟作为 UI 开发的参考点以及用于分析和调试的可视化图表时，这特别有用。如果您没有在上下文中添加视觉效果，那么向 Claude 明确说明结果具有视觉吸引力的重要性仍然会有所帮助。

![Mention files you want Claude to look at or work on](../../media/6b61ecd71952.webp)

### c.提及您希望Claude查看或处理的文件

使用制表符补全功能快速引用存储库中任何位置的文件或文件夹，帮助 Claude 查找或更新正确的资源。

![Give Claude URLs](../../media/f192efcded62.webp)

### d.给Claude网址

将特定 URL 粘贴到提示旁边，以便 Claude 获取和阅读。要避免出现针对相同域（例如 docs.foo.com）的权限提示，请使用* *`/permissions` 将域添加到您的白名单。

### e.尽早且经常纠正航向

虽然自动接受模式（Shift+Tab 切换）可以让 Claude 自主工作，但通过成为积极的协作者并指导 Claude 的方法，您通常会获得更好的结果。一开始就向Claude彻底解释任务可以获得最好的结果，但你也可以随时纠正Claude。

这四个工具有助于修正方向：

- **让 Claude 在编码之前制定计划**。明确告诉它不要编码，直到你确认它的计划看起来不错。
- 按 Escape 键可在任何阶段（思考、工具调用、文件编辑）打断 Claude，保留上下文，以便您可以重定向或扩展指令。
- **双击 Esc 键可跳回历史记录**、编辑先前的提示并探索不同的方向。您可以编辑提示并重复，直到获得所需的结果。
- **要求 Claude 撤消更改**，通常与选项 #2 结合使用，以采取不同的方法。

尽管 Claude Code 有时会在第一次尝试时就完美地解决问题，但使用这些校正工具通常会更快地产生更好的解决方案。

### f.使用 `/clear` 保持上下文聚焦

在长时间会话期间，Claude 的上下文窗口可能会充满不相关的对话、文件内容和命令。 This can reduce performance and sometimes distract Claude.在任务之间频繁使用`/clear`命令来重置上下文窗口。

### g。使用清单和草稿本处理复杂的工作流程

对于具有多个步骤或需要详尽解决方案的大型任务（例如代码迁移、修复大量 lint 错误或运行复杂的构建脚本），可以通过让 Claude 使用 Markdown 文件（甚至 GitHub 问题！）作为清单和工作便笺簿来提高性能：

例如，要修复大量 lint 问题，您可以执行以下操作：

1. **告诉 Claude 运行 lint 命令**并将所有产生的错误（包含文件名和行号）写入 Markdown 检查表
1. **指示 Claude 逐一解决每个问题**，在检查并移至下一个之前进行修复和验证

### h.将数据传递给Claude

有多种方法可以向 Claude 提供数据：

- 直接**复制并粘贴**到您的提示中（最常见的方法）
- **通过管道传输到 Claude Code**（例如，`cat foo.txt | claude`），对于日志、CSV 和大数据特别有用
- **告诉 Claude 通过 bash 命令、MCP 工具或自定义斜杠命令提取数据**
- **要求 Claude 读取文件**或获取 URL（也适用于图像）

大多数会议都涉及这些方法的组合。例如，您可以通过管道输入日志文件，然后告诉 Claude 使用工具提取其他上下文来调试日志。

## 5. 使用无头模式自动化基础设施

Claude Code包含[无头模式](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#automate-ci-and-infra-workflows)，适用于CI、预提交钩子、构建脚本和自动化等非交互式场景。使用`-p`标志配合提示词可以启用无头模式，使用`--output-format stream-json`则用于流式传输JSON输出。

请注意，无头模式不会在会话之间保留。您必须每次会话时重新触发它。

### a. 使用Claude进行问题分类

无头模式可以支持由GitHub事件触发的自动化操作，例如当您的仓库中创建新问题时。例如，公共[Claude Code仓库](https://github.com/anthropics/claude-code/blob/main/.github/actions/claude-issue-triage-action/action.yml)使用Claude检查新出现的问题并分配适当的标签。

### b. 将Claude用作代码检查工具

Claude Code 可以提供超越传统 linting 工具检测范围的[主观代码审查](https://github.com/anthropics/claude-code-action/blob/main/action.yml)，识别拼写错误、陈旧注释、误导性函数或变量名称等问题。

## 6. 使用多 Claude 工作流程进行升级

除了独立使用之外，一些最强大的应用程序还涉及并行运行多个 Claude 实例：

### a.让Claude写代码；使用另一个Claude来验证

一种简单但有效的方法是让一个Claude编写代码，而另一个人检查或测试代码。与与多个工程师合作类似，有时拥有单独的上下文是有益的：

1. 使用Claude写代码
1. 运行 `/clear` 或在另一个终端中启动第二个 Claude
1. 让第二个Claude回顾一下第一个Claude的作品
1. 启动另一个 Claude（或再次`/clear`）来阅读代码并查看反馈
1. 根据反馈，让这个 Claude 编辑代码

你也可以用测试来实现类似的功能：让一个 Claude 编写测试代码，然后让另一个 Claude 编写代码使测试通过。你甚至可以让你的 Claude 实例相互交流，给它们分别独立的工作终端，并指示哪个终端负责编写、哪个负责读取。

这种分离通常比让一个 Claude 处理所有事情能取得更好的效果。

### b. 拥有多个仓库版本

许多 Anthropic 的工程师不会等待 Claude 完成每个步骤，而是这样做：

1. **在不同的文件夹中创建3-4个git版本**
1. **在每个文件夹中**打开不同的终端标签页
1. **在每个文件夹中启动Claude**，分配不同的任务
1. **循环进行**以检查进度并批准/拒绝权限请求

### c. 使用git worktrees

这种方法适用于多个独立任务，为多个结账提供了一种更轻量级的替代方案。 Git 工作树允许您将同一存储库中的多个分支检出到不同的目录中。每个工作树都有自己的工作目录，其中包含独立的文件，同时共享相同的 Git 历史记录和引用日志。

使用 git worktrees 使您能够在项目的不同部分同时运行多个 Claude 会话，每个会话都专注于自己的独立任务。例如，您可能让一个Claude重构您的身份验证系统，而另一个则构建一个完全不相关的数据可视化组件。由于任务不重叠，每个 Claude 都可以全速工作，无需等待对方的更改或处理合并冲突：

1. **创建工作树**：`git worktree add ../project-feature-a feature-a`
1. **在每个工作树中启动 Claude**：`cd ../project-feature-a && claude`
1. **根据需要创建其他工作树**（在新终端选项卡中重复步骤 1-2）

一些提示：

- 使用一致的命名约定
- 每个工作树维护一个终端选项卡
- 如果您在 Mac 上使用 iTerm2，请在 Claude 需要关注时[设置通知](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code/overview#notification-setup)
- 对不同的工作树使用单独的 IDE 窗口
- 完成后清理：`git worktree remove ../project-feature-a`

### d.使用无头模式与自定义线束

`claude -p`（无头模式）以编程方式将 Claude Code 集成到更大的工作流程中，同时利用其内置工具和系统提示。使用无头模式有两种主要模式：

1. **扇出**处理大型迁移或分析（例如，分析数百个日志中的情绪或分析数千个 CSV）：

1. 让Claude编写一个脚本来生成任务列表。例如，生成一个包含2000个文件的任务列表，这些文件需要从框架A迁移到框架B。
1. 遍历这些任务，针对每个任务以编程方式调用Claude，并给出任务以及它可以使用的一组工具。例如：`claude -p “migrate foo.py from React to Vue. When you are done, you MUST return the string OK if you succeeded, or FAIL if the task failed.” --allowedTools Edit Bash(git commit:*)`
1. 多次运行该脚本，并优化提示词以获得预期结果。

2. **流水线处理**将Claude集成到现有的数据/处理流水线中：

1. 调用`claude -p “<your prompt>” --json | your_command`，其中`your_command`是你的处理流水线的下一步操作
1. 就是这样！JSON输出（可选）可以帮助提供结构，从而更轻松地实现自动化处理。

对于这两种用例，使用`--verbose`标志来调试Claude调用可能会很有帮助。我们通常建议在生产环境中关闭详细模式，以获得更清晰的输出。

您在使用Claude Code时有哪些建议和最佳实践？请标记@AnthropicAI，这样我们就能看到您正在构建的内容！
---

## 致谢

由鲍里斯·切尔尼撰写。这项工作借鉴了更广泛的 Claude Code 用户社区的最佳实践，他们的创造性方法和工作流程不断激励着我们。还要特别感谢 Daisy Hollman、Ashwin Bhat、Cat Wu、Sid Bidasaria、Cal Rueb、N.T.A.、Barry Zhu、Drew Hodun 和许多其他 Anthropic 工程师，他们对 Claude Code 的宝贵见解和实践经验帮助形成了这些建议。
