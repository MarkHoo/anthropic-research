---
title: "针对长期运行的代理，我们有有效的管理方法。"
lang: zh
source: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
published: 2025-11-26
updated: 2026-10-18T21:26:39Z
categories: ["engineering"]
tags: ["Agents", "Context engineering", "Coding", "Claude Developer Platform"]
---

# 针对长期运行的代理，我们有有效的管理方法。

> 发布时间：2025-11-26 ｜ 分类：工程

**摘要：** 我们提出了一种双管齐下的解决方案，使Claude Agent SDK能够在多个上下文窗口中有效运行：一个初始化代理在第一次运行时设置环境，以及一个编码代理负责在每次会话中逐步推进工作，同时为下一次会话留下清晰的痕迹。

> 原文：[https://www.anthropic.com/research/effective-harnesses-for-long-running-agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

随着人工智能代理能力不断提升，开发者越来越要求它们承担需要数小时甚至数天才能完成的复杂任务。然而，让代理在多个上下文窗口中保持持续进展仍是一个未解决的问题。

长期运行代理的核心挑战在于它们必须在独立会话中工作，每个新会话开始时都没有之前任务的记忆。想象一个由轮班工作的工程师组成的软件项目，每个新工程师到来时都没有上一个班次的情况记录。由于上下文窗口有限，且大多数复杂项目无法在单个窗口内完成，因此代理需要一种方法来连接不同的编码会话。

我们提出了一种双层解决方案，使[Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview)能够在多个上下文窗口中有效运行：一个**初始化代理**，在首次运行时设置环境；以及一个**编码代理**，负责在每次会话中逐步推进工作，同时保留清晰的痕迹供下一个会话使用。您可以在随附的[快速入门指南](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous Coding)中找到代码示例。

## 长期存在的代理问题

Claude Agent SDK是一个强大的通用智能体工具包，擅长编码以及其他需要模型使用工具来收集上下文、规划和执行的任务。它具备诸如压缩等上下文管理功能，使智能体能够在不耗尽上下文窗口的情况下完成任务。理论上，基于这种设置，智能体应该能够持续进行有用的工作，时间长短不限。

然而，仅依靠压缩是不够的。即使是一个像Opus 4.5这样的前沿编码模型，在Claude Agent SDK中循环运行于多个上下文窗口中，如果只被给予高级提示，例如“构建一个[claude.ai](http://claude.ai)的克隆版”，则无法构建出高质量的网页应用。

Claude的失败表现为两种模式。首先，代理倾向于同时尝试做太多事情——基本上就是试图一次性完成整个应用。通常，这导致模型在实现过程中因上下文不足而中断，使得下一轮会话必须以部分未实现且无文档的特征开始。然后，代理不得不猜测发生了什么，并花费大量时间尝试让基本应用重新运行。即使使用压缩技术，也常常无法完美地传递清晰指令给下一个代理。

第二种失败模式往往会在项目后期出现。当一些功能已经构建完成后，后续的代理实例会查看情况，看到已取得的进展，便认为任务完成。

这将问题分为两部分。首先，我们需要建立一个初始环境，为特定提示所要求的所有功能奠定基础，使代理能够逐步、逐个功能地工作。其次，我们应该提示每个代理朝着其目标逐步前进，同时在会话结束时保持环境状态整洁。所谓“整洁状态”，指的是适合合并到主分支的代码状态：没有重大错误，代码有序且文档齐全，通常开发者可以轻松开始新功能的开发，而无需先清理无关的混乱。

在内部实验时，我们采用两部分的解决方案来解决这些问题：

1. 初始化代理：第一个代理会话使用一种专门的提示词，要求模型设置初始环境：一个`init.sh`脚本、一个记录代理所做工作的claude-progress.txt文件，以及一个显示添加文件的初始git提交。
1. 编码代理：每个后续会话要求模型进行逐步进展，并留下结构化的更新。<sup>1</sup>

这里的关键洞察是找到一种方法，让代理在新的上下文窗口开始时能够快速理解工作状态，这是通过claude-progress.txt文件与git历史记录共同实现的。这些做法的灵感来自于了解有效的软件工程师每天做什么。

## 环境管理

在更新的[Claude 4提示词指南](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices#multi-context-window-workflows)中，我们分享了一些多上下文窗口工作流程的最佳实践，包括一种工具结构，该结构使用“针对第一个上下文窗口不同的提示词”。这种“不同的提示词”要求初始化代理设置好所有必要的上下文环境，以便后续的编码代理能够有效工作。在这里，我们将深入介绍这种环境中的一些关键组成部分。

### 功能列表

为了解决代理一次就完成应用任务或过早认为项目完成的问题，我们提示初始化代理编写一份包含各种功能要求的综合文件，以进一步扩展用户的初始提示。在[claude.ai](http://claude.ai)的克隆示例中，这意味着有超过200项功能，例如“用户可以打开新的聊天窗口，输入查询内容，按回车键，然后看到AI的回复”。这些功能最初都被标记为“失败”，以便后续的编码代理能够清楚地了解完整功能的样子。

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

我们提示编码代理仅通过更改某个字段的状态来编辑该文件，并使用诸如“不允许删除或编辑测试，因为这可能导致功能缺失或出错”这样的严格指令。经过一些实验后，我们决定使用JSON格式，因为与Markdown文件相比，模型不太可能不当修改或覆盖JSON文件。

### 逐步进展

在初步的环境搭建之后，下一次编码代理的迭代被要求一次只处理一个功能。这种逐步方法对于解决代理同时处理过多问题的倾向至关重要。

虽然采用逐步进行的方式，但在进行代码修改后确保模型处于干净状态仍然至关重要。在我们的实验中，我们发现实现这一行为的最佳方法 adalah 要求模型将其进度提交到 git 中，并使用描述性的提交信息，同时将进度总结写入进度文件。这样模型就可以利用 git 来撤销错误的代码修改，并恢复代码库的正常工作状态。

这些方法还提高了效率，因为它们消除了智能体需要猜测发生了什么并花费时间试图让基本应用重新运行的需求。

### 测试

我们观察到最后一个主要故障模式是，Claude倾向于在没有适当测试的情况下将功能标记为已完成。在没有明确提示的情况下，Claude会进行代码修改，甚至使用单元测试或`curl`命令在开发服务器上进行测试，但无法识别该功能是否真正能够端到端运行。

在构建Web应用的过程中，一旦明确提示使用浏览器自动化工具，并像人类用户一样进行所有测试，Claude在验证功能端到端方面表现良好。

![通过Puppeteer MCP服务器，Claude在测试claude.ai克隆版本时拍摄了截图。](../../media/72c77151c7c7.webp)

*通过Puppeteer MCP服务器，Claude在测试claude.ai克隆版本时拍摄了截图。*

提供这类测试工具极大地提高了性能，因为代理能够识别并修复那些仅凭代码无法发现的错误。

仍有一些问题存在，比如 Claude 的视觉限制以及浏览器自动化工具的限制，使得难以识别所有类型的错误。例如，Claude 无法通过 Puppeteer MCP 看到浏览器原生提醒模态窗口，依赖这些模态窗口的功能因此更容易出现错误。

## 快速上手

在以上一切就绪之后，每个编程代理都被要求执行一系列步骤来熟悉环境，其中一些步骤相当基础但仍然很有帮助：

1. *运行 **`pwd`**以查看您正在工作的目录。您只能编辑该目录中的文件。*
1. *阅读 git 日志和进度文件，以便了解最近完成了哪些工作。*
1. *阅读功能列表文件，选择尚未完成但优先级最高的功能进行开发。*

这种方法在每次会话中能节省 Claude 一些标记，因为它不需要去思考如何测试代码。此外，让初始化代理编写一个 init.sh脚本也很有效，该脚本可以运行开发服务器，然后在实现新功能之前进行基本的端到端测试。

对于 claude.ai 的克隆版本来说，这意味着代理总是启动本地开发服务器，并使用 Puppeteer MCP 开始新的聊天、发送消息并接收回复。这样就能确保 Claude 能够快速识别应用程序是否处于故障状态，并立即修复现有问题。如果代理开始实现新功能，可能会使问题更加严重。

鉴于以上情况，典型的会话开始时会有以下助手消息：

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

**代理故障模式与解决方案**

| **问题** | **初始化代理行为** | **编码代理行为** |
|---|---|---|
| Claude 过早地宣布整个项目已经完成。 | 建立功能列表文件：根据输入规范，创建一个结构化的 JSON 文件，其中包含端到端功能的描述列表。 | 在会话开始时读取功能列表文件，选择一项功能开始工作。 |
| Claude 使环境处于存在错误或未记录进展的状态。 | 初始化一个 git 代码仓库和进度记录文件。 | 通过阅读进度记录文件和 git 提交日志来开始会话，并在开发服务器上运行基本测试以发现任何未记录的错误。通过编写 git 提交和进度更新来结束会话。 |
| Claude 过早标记功能为已完成。 | 建立功能列表文件。 | 自行验证所有功能。只有在仔细测试后才能将功能标记为“通过”。 |
| Claude 需要花时间研究如何运行应用程序。 | 编写一个可以运行开发服务器的 `init.sh` 脚本。 | 通过阅读`init.sh`开始会话。 |

*总结四种常见的故障模式及解决方案，这些适用于长期运行的AI代理。*

## 未来工作

本研究展示了一种可能的解决方案集，用于长期运行的代理系统，使模型能够在多个上下文窗口中逐步进步。然而，仍有许多问题尚未解决。

最值得注意的是，目前尚不清楚单一通用编程代理是否能在不同上下文中表现最佳，或者通过多代理架构能否获得更好的性能。看来，像测试代理、质量保证代理或代码清理代理这样的专业代理，在软件开发生命周期中的子任务上可能表现得更好。

此外，此演示版本专为全栈Web应用开发而优化。未来的发展方向是将这些发现推广到其他领域。很可能这些经验中的一些或所有内容可以应用于例如科学研究或财务建模中所需的长期运行代理任务类型。
---

## 注释

<sup>1</sup>在本文中，我们将它们称为不同的智能体，仅因为它们的初始用户提示不同。系统提示、工具集以及整体智能体框架在其他方面则完全相同。
---

## 致谢

由贾斯汀·扬撰写。特别感谢大卫·赫舍伊、普里特维·拉贾萨克尔安、杰里米·哈德菲尔德、纳亚·布斯卡尔、迈克尔·廷利、杰西·穆、杰克·伊顿、马里乌斯·布莱安达拉、玛吉·沃、佩德拉姆·纳维德、纳丁·亚瑟和亚历克斯·诺托夫的贡献。

这项工作体现了Anthropic多个团队的共同努力，使得Claude能够安全地进行长期范围的自主软件工程工作，尤其是代码强化学习与Claude Code团队。有兴趣贡献力量的候选人欢迎在[anthropic.com/careers](http://anthropic.com/careers)提交申请。
