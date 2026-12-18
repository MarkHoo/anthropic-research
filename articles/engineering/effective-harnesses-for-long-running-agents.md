---
title: "长时运行智能体的有效脚手架"
lang: zh
source: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
published: 2025-11-26
updated: 2026-10-18T21:26:39Z
categories: ["engineering"]
tags: ["Agents", "Context engineering", "Coding", "Claude Developer Platform"]
---

# 长时运行智能体的有效脚手架

> 发布时间：2025-11-26 ｜ 分类：工程

**摘要：** 我们提出一套双管齐下的方案，让 Claude Agent SDK 能跨多个上下文窗口有效工作：一个在首次运行时搭好环境的初始化智能体，以及一个在每次会话中负责取得增量进展、并为下次会话留下清晰产物的编程智能体。

> 原文：[https://www.anthropic.com/research/effective-harnesses-for-long-running-agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

随着 AI 智能体能力增强，开发者越来越多地让它们承担需要数小时甚至数天工作的复杂任务。然而，让智能体在多个上下文窗口之间保持稳定进展，仍是个未解难题。

长时运行智能体的核心挑战在于：它们必须以离散会话的方式工作，而每个新会话开始时都对之前发生的一切毫无记忆。设想一个软件项目由轮班工程师来做，每位新来的工程师都不记得上一班发生了什么。由于上下文窗口有限，而多数复杂项目无法在单个窗口内完成，智能体需要某种办法来衔接各次编程会话。

我们提出一套双管齐下的方案，让 [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) 能跨多个上下文窗口有效工作：一个**初始化智能体**在首次运行时搭好环境；一个**编程智能体**负责在每次会话中取得增量进展，同时为下次会话留下清晰产物。代码示例见配套的[快速上手项目](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding)。

## 长时运行智能体问题

Claude Agent SDK 是一套强大、通用的智能体脚手架，擅长编程，也擅长其他需要模型调用工具来收集上下文、规划并执行的任务。它具备压缩（compaction）等上下文管理能力，使智能体能在不耗尽上下文窗口的情况下持续处理任务。理论上，有了这套机制，智能体应当能把有用的工作任意长时间地做下去。

然而，光有压缩还不够。开箱即用地看，即便是 Opus 4.5 这样的前沿编程模型，在 Claude Agent SDK 上跨多个上下文窗口循环运行，若只给一句高层提示（比如“做一个 [claude.ai](http://claude.ai) 的克隆”），也做不出生产级的 Web 应用。

Claude 的失败表现为两种模式。第一，智能体往往试图一次做太多——基本上想一口气把应用做出来。这常导致模型在实现途中耗尽上下文，让下一次会话面对一个功能做了一半、又没文档的状态；智能体只好猜测之前发生了什么，并花大量时间先把基础应用重新弄跑。即便有压缩也会这样，因为压缩并不总能给下一个智能体传递足够清晰的指令。

第二种失效模式常出现在项目后期：某些功能已经做完后，后来的一个智能体实例四处看看，发现已有进展，便宣布任务完成。

这把问题拆成了两部分。首先，需要搭好一个初始环境，为给定提示所要求的*全部*功能打下地基，让智能体得以一步步、一个功能一个功能地推进。其次，应当提示每个智能体朝目标取得增量进展，同时在会话结束时把环境留在干净状态。所谓“干净状态”，指的是那种适合合入主分支的代码：没有重大 bug、代码整齐且文档齐全，总体上开发者能直接开工做新功能，而不必先清理一堆无关的烂摊子。

在内部实验中，我们用一套两部分的方案解决这些问题：

1. 初始化智能体：第一个智能体会话使用专用提示，请模型搭好初始环境：一个 `init.sh` 脚本、一个记录各智能体所做工作的 claude-progress.txt 文件，以及一次表明新增了哪些文件的初始 git 提交。
1. 编程智能体：此后每次会话都请模型取得增量进展，再留下结构化的更新。<sup>1</sup>

这里的关键洞见，是找到一种办法，让智能体在上下文窗口全新开始时能迅速弄清工作状态；这一点靠 claude-progress.txt 文件配合 git 历史实现。这些做法的灵感，来自对优秀软件工程师日常习惯的了解。

## 环境管理

在更新后的 [Claude 4 提示词指南](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices#multi-context-window-workflows)中，我们分享过多上下文窗口工作流的一些最佳实践，其中包括一种“为第一个上下文窗口使用不同提示词”的脚手架结构。这个“不同提示词”要求初始化智能体把后续编程智能体高效工作所需的全部上下文搭进环境。这里，我们更深入地讲讲这类环境的几个关键组件。

### 功能清单

为解决智能体一口气做完整应用、或过早认定项目完成的问题，我们提示初始化智能体写一份详尽的功能需求文件，把用户最初的提示展开。在 [claude.ai](http://claude.ai) 克隆这个例子里，这意味着 200 多项功能，比如“用户可以开启一段新对话、输入问题、按回车，然后看到 AI 的回复”。这些功能起初全部标为“未通过”，让后续编程智能体对完整功能长什么样有清晰轮廓。

```
{
    "category": "functional",
    "description": "New chat button creates a fresh conversation",
    "steps": [
      "Navigate to main interface",
      "Click the 'New Chat' button",
      "Verify a new conversation is created",
      "Check that chat area shows welcome state",
      "Verify conversation appears in sidebar"
    ],
    "passes": false
  }

```

我们提示编程智能体只能通过修改 passes 字段的状态来编辑这个文件，并使用措辞强硬的指令，如“删除或修改测试是不可接受的，因为这可能导致功能缺失或带 bug”。几番试验后，我们选定用 JSON 存它，因为相比 Markdown 文件，模型不太会不恰当地改动或覆盖 JSON 文件。

### 增量进展

有了这套初始环境脚手架，下一轮编程智能体便被要求一次只做一个功能。这种增量做法，被证明是纠正智能体“一次做太多”倾向的关键。

一旦转为增量推进，模型在改完代码后把环境留在干净状态仍至关重要。实验中我们发现，引出这一行为最好的办法，是请模型把进展以描述清晰的提交信息提交到 git，并在进度文件里写下进展摘要。这让模型能借 git 回退糟糕的代码改动、恢复代码库可用的状态。

这些做法也提升了效率，因为智能体不再需要猜测之前发生过什么，也不必花时间先把基础应用重新弄跑。

### 测试

我们观察到的最后一个主要失效模式，是 Claude 倾向于在没做充分测试时就把功能标为完成。若不明确提示，Claude 会改代码，甚至用单元测试或针对开发服务器运行 `curl` 命令做测试，却没能意识到该功能端到端并不工作。

在构建 Web 应用的场景里，一旦明确提示 Claude 使用浏览器自动化工具、像人类用户那样完成全部测试，它在端到端验证功能上大多做得不错。

![Claude 在测试 claude.ai 克隆时通过 Puppeteer MCP 服务器截取的截图。](../../media/72c77151c7c7.webp)

*Claude 在测试 claude.ai 克隆时通过 Puppeteer MCP 服务器截取的截图。*

给 Claude 提供这类测试工具显著提升了表现，因为智能体得以发现并修复那些单看代码并不明显的 bug。

仍有一些问题，比如 Claude 的视觉能力与浏览器自动化工具的局限，使它难以识别每一类 bug。例如，Claude 通过 Puppeteer MCP 看不到浏览器原生的 alert 弹窗，因而依赖这些弹窗的功能往往 bug 更多。

## 快速进入状态

以上都就位后，每个编程智能体都会被提示先走一遍步骤来摸清状况，其中有些相当基础，但依然有用：

1. *运行 **`pwd`** 查看当前工作目录。你只能编辑该目录下的文件。*
1. *阅读 git 日志和进度文件，快速了解最近做了哪些工作。*
1. *阅读功能清单文件，选一个尚未完成、优先级最高的功能来做。*

这种做法每次会话都能替 Claude 省下一些 token，因为它不必再琢磨该怎么测试代码。让初始化智能体写一个 init.sh 脚本来启动开发服务器也有帮助，然后在实现新功能前先跑一遍基础的端到端测试。

在 claude.ai 克隆这个例子里，这意味着智能体总是先启动本地开发服务器，再用 Puppeteer MCP 开启一段新对话、发送一条消息并收到回复。这确保 Claude 能迅速发现应用是否处于坏掉的状态，并立即修掉已有 bug。倘若智能体径直去实现新功能，很可能把问题弄得更糟。

综合以上，一次典型会话会以如下一串助手消息开场：

```
[Assistant] I'll start by getting my bearings and understanding the current state of the project.
[Tool Use] <bash - pwd>
[Tool Use] <read - claude-progress.txt>
[Tool Use] <read - feature_list.json>
[Assistant] Let me check the git log to see recent work.
[Tool Use] <bash - git log --oneline -20>
[Assistant] Now let me check if there's an init.sh script to restart the servers.
<Starts the development server>
[Assistant] Excellent! Now let me navigate to the application and verify that some fundamental features are still working.
<Tests basic functionality>
[Assistant] Based on my verification testing, I can see that the fundamental functionality is working well. The core chat features, theme switching, conversation loading, and error handling are all functioning correctly. Now let me review the tests.json file more comprehensively to understand what needs to be implemented next.
<Starts work on a new feature>
```

**智能体失效模式与解法**

| **Problem** | **Initializer Agent Behavior ** | **Coding Agent Behavior** |
|---|---|---|
| Claude declares victory on the entire project too early. | Set up a feature list file: based on the input spec, set up a structured JSON file with a list of end-to-end feature descriptions. | Read the feature list file at the beginning of a session. Choose a single feature to start working on. |
| Claude leaves the environment in a state with bugs or undocumented progress. | An initial git repo and progress notes file is written. | Start the session by reading the progress notes file and git commit logs, and run a basic test on the development server to catch any undocumented bugs. End the session by writing a git commit and progress update. |
| Claude marks features as done prematurely. | Set up a feature list file. | Self-verify all features. Only mark features as “passing” after careful testing. |
| Claude has to spend time figuring out how to run the app. | Write an `init.sh` script that can run the development server. | Start the session by reading `init.sh`. |

*总结长时运行 AI 智能体中四种常见的失效模式及其解法。*

## 后续工作

这项研究展示了一套在长时运行智能体脚手架中可行的解法，让模型能跨多个上下文窗口取得增量进展。不过仍有若干开放问题。

最突出的一点是：究竟是单个通用编程智能体在各种情境下表现最好，还是多智能体架构能取得更好表现，目前仍不清楚。像测试智能体、质量保证智能体、代码清理智能体这样的专门智能体，似乎有理由在软件开发生命周期的各个子任务上做得更好。

另外，这个演示是针对全栈 Web 应用开发做优化的。未来方向是把这些发现推广到其他领域。很可能其中部分乃至全部经验，都能用于科学研究或金融建模等领域所需的长时运行智能体任务。
---

## 注释

<sup>1</sup>这里之所以称它们为不同的智能体，仅仅因为它们的初始用户提示不同；系统提示、工具集和整体智能体脚手架除此之外完全相同。
---

## 致谢

作者 Justin Young。特别感谢 David Hershey、Prithvi Rajasakeran、Jeremy Hadfield、Naia Bouscal、Michael Tingley、Jesse Mu、Jake Eaton、Marius Buleandara、Maggie Vo、Pedram Navid、Nadine Yasser 和 Alex Notov 的贡献。

这项成果凝聚了 Anthropic 多个团队的共同努力，让 Claude 得以安全地完成长周期自主软件工程，尤其是代码强化学习与 Claude Code 团队。有意参与的候选人欢迎到 [anthropic.com/careers](http://anthropic.com/careers) 申请。
