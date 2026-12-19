---
title: "用 Agent Skills 让智能体胜任真实世界"
lang: zh
source: "https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills"
published: 2025-10-16
updated: 2026-10-18T21:26:58Z
categories: ["engineering"]
tags: ["Agent Skills", "Agents", "Context engineering", "Tool use", "Claude Code"]
---

# 用 Agent Skills 让智能体胜任真实世界

> 发布时间：2025-10-16 ｜ 分类：工程

**摘要：** Claude 很强大，但真实工作需要流程性知识和组织上下文。我们推出 Agent Skills——一种用文件和文件夹构建专用智能体的新方式。

> 原文：[https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)

<b>更新</b>（2025-12-18）

我们已将 Agent Skills 作为开放标准发布，以支持跨平台移植。

---

随着模型能力不断提升，我们已经能够构建与完整计算环境交互的通用智能体。例如 [Claude Code](https://claude.com/product/claude-code) 就能借助本地代码执行和文件系统完成跨领域的复杂任务。但随着这些智能体越来越强大，我们需要更可组合、更可扩展、更可移植的方式，为它们装备特定领域的专业知识。

这促使我们创建了 <b>[Agent Skills](https://www.anthropic.com/news/skills)</b>：把指令、脚本和资源组织成有序的文件夹，让智能体可以动态发现并加载，从而在特定任务上表现得更好。<b> </b>Skills 把你的专业知识打包成可组合的资源供 Claude 使用，从而扩展 Claude 的能力，把通用智能体变成契合你需求的专用智能体。

为智能体构建一项技能，就像给新员工准备一份入职指南。如今不必再为每个用例打造零散的定制智能体，任何人都可以通过沉淀和分享流程性知识，用可组合的能力来定制自己的智能体。本文会解释 Skills 是什么、如何运作，并分享构建自有技能的最佳实践。

![一项技能就是一个目录，其中包含一个 SKILL.md 文件；该文件里又组织着指令、脚本和资源的文件夹，为智能体提供额外能力。](../../media/7449402c1e56.webp)

<em>一项技能就是一个目录，其中包含一个 SKILL.md 文件；该文件里又组织着指令、脚本和资源的文件夹，为智能体提供额外能力。</em>

## 技能的解剖结构

要看看 Skills 如何发挥作用，我们来看一个真实案例：[Claude 最近上线的文档编辑能力](https://www.anthropic.com/news/create-files)背后的一项技能。Claude 在理解 PDF 方面已经懂得很多，但直接操作 PDF 的能力有限（例如填写表单）。这个 [PDF 技能](https://github.com/anthropics/skills/tree/main/document-skills/pdf)让我们把这些新能力交给 Claude。

最简单的形式下，一项技能就是一个包含 `SKILL.md file` 的目录。该文件必须以 YAML frontmatter 开头，其中包含一些必需元数据：`name` 和 `description`。启动时，智能体会把每项已安装技能的 `name` 和 `description` 预先加载进系统提示。

这份元数据是<i>渐进式披露</i>的<b>第一层</b>：它只提供刚好够用的信息，让 Claude 知道何时该用哪项技能，而不必把技能全部加载进上下文。文件的实际正文则是<b>第二层</b>细节。如果 Claude 认为某项技能与当前任务相关，它会通过把完整的 `SKILL.md` 读入上下文来加载该技能。

![SKILL.md 文件必须以 YAML Frontmatter 开头，其中包含文件名和描述，并会在启动时加载进系统提示。](../../media/970601d71dba.webp)

<em>SKILL.md 文件必须以 YAML Frontmatter 开头，其中包含文件名和描述，并会在启动时加载进系统提示。</em>

随着技能变复杂，它可能包含过多上下文，无法塞进单个 `SKILL.md`，也可能包含只在特定场景下才相关的上下文。这时，技能可以在技能目录内捆绑额外文件，并在 `SKILL.md` 中按名称引用它们。这些被链接的额外文件构成<b>第三层</b>（以及更深层）的细节，Claude 可以只在需要时选择去浏览和发现。

在下方的 PDF 技能中，`SKILL.md` 引用了技能作者选择随核心 `SKILL.md` 一并捆绑的两个额外文件（`reference.md` 和 `forms.md`）。通过把填写表单的指令移到单独的文件（`forms.md`）中，技能作者得以让技能核心保持精简，并相信 Claude 只会在填写表单时才去读 `forms.md`。

![你可以通过额外的文件把更多上下文纳入技能，再由 Claude 依据系统提示来触发它们。](../../media/6b5d9e540d7e.webp)

<em>你可以通过额外的文件把更多上下文纳入技能，再由 Claude 依据系统提示来触发它们。</em>

渐进式披露是让 Agent Skills 兼具灵活性和可扩展性的核心设计原则。就像一本编排得当的手册，先给目录，再给具体章节，最后是详尽的附录；技能让 Claude 只在需要时加载信息：

![This image depicts how progressive disclosure of context in Skills.](../../media/57d9bd47158d.webp)

拥有文件系统和代码执行工具的智能体，在处理某项特定任务时，并不需要把一项技能的全部内容读进上下文窗口。这意味着一项技能可以捆绑的上下文量实际上没有上限。

### 技能与上下文窗口

下图展示了当一项技能被用户消息触发时，上下文窗口如何变化。

![技能通过你的系统提示在上下文窗口中被触发。](../../media/3d55383b0784.webp)

<em>技能通过你的系统提示在上下文窗口中被触发。</em>

图中所示的操作顺序：

1. 起初，上下文窗口中有核心系统提示、每项已安装技能的元数据，以及用户的初始消息；
1. Claude 通过调用 Bash 工具读取 `pdf/SKILL.md` 的内容来触发 PDF 技能；
1. Claude 选择读取技能所捆绑的 `forms.md` 文件；
1. 最后，Claude 已从 PDF 技能中加载了相关指令，于是继续执行用户的任务。

### 技能与代码执行

技能还可以包含代码，供 Claude 自行判断作为工具来执行。

大语言模型擅长许多任务，但某些操作更适合用传统代码执行来完成。例如，靠生成令牌来给一个列表排序，远比直接跑一个排序算法昂贵得多。除了效率考虑，许多应用还需要只有代码才能提供的确定性可靠性。

在我们的例子中，PDF 技能包含一段预先写好的 Python 脚本，用于读取 PDF 并提取所有表单字段。Claude 可以运行这段脚本，而不必把脚本或 PDF 加载进上下文。而且由于代码是确定性的，这一工作流既稳定又可重复。

![技能同样可以包含代码，让 Claude 根据任务性质自行决定作为工具来执行。](../../media/5744bf938026.webp)

<em>技能同样可以包含代码，让 Claude 根据任务性质自行决定作为工具来执行。</em>

## 开发与评估技能

以下是一些上手编写与测试技能的实用建议：

- <b>从评估入手：</b>让智能体跑一批有代表性的任务，观察它们在哪里卡壳、哪里需要额外上下文，从而找出能力上的具体缺口。然后逐步构建技能来补齐这些短板。
- <b>为规模而设计： </b>当 `SKILL.md` 文件变得臃肿时，把内容拆到单独的文件里并引用它们。如果某些上下文彼此互斥或很少同时使用，保持路径分离能减少令牌消耗。最后，代码既可以充当可执行工具，也可以充当文档；应当明确 Claude 该直接运行脚本，还是把它读进上下文作为参考。
- <b>从 Claude 的视角思考：</b>观察 Claude 在真实场景中如何使用你的技能，并据此迭代：留意意外的执行轨迹，或是对某些上下文的过度依赖。尤其要关注技能的 `name` 和 `description`——Claude 会依据它们来决定是否针对当前任务触发该技能。
- <b>与 Claude 一起迭代：</b>当你和 Claude 一起做某项任务时，让它把成功的做法和常见错误沉淀成技能里可复用的上下文与代码。如果它用技能完成任务时跑偏了，让它自我反思哪里出了问题。这个过程能帮你发现 Claude 真正需要什么上下文，而不必事先凭空猜测。

### 使用 Skills 时的安全考量

Skills 通过指令和代码为 Claude 赋予新能力。这固然让它们很强大，但也意味着恶意技能可能在使用它们的环境中引入漏洞，或指使 Claude 外泄数据、采取非预期的行动。

我们建议只从可信来源安装技能。若要从可信度较低的来源安装，使用前务必彻底审查：先通读技能所捆绑文件的内容，弄清它做什么，尤其留意代码依赖以及图像、脚本等捆绑资源。同样，也要留意技能中那些要求 Claude 连接可能不可信的外部网络来源的指令或代码。

## Skills 的未来

[目前，Agent Skills 已获得支持](https://www.anthropic.com/news/skills)，覆盖 [Claude.ai](http://claude.ai)、Claude Code、Claude Agent SDK 和 Claude 开发者平台。

未来几周，我们会继续增加功能，覆盖创建、编辑、发现、分享和使用 Skills 的完整生命周期。我们尤其期待 Skills 能帮助组织与个人把自己的上下文和工作流分享给 Claude。我们也会探索 Skills 如何与 [模型上下文协议](https://modelcontextprotocol.io/)（MCP）服务器形成互补，教会智能体涉及外部工具与软件的更复杂工作流。

更长远地看，我们希望让智能体能够自行创建、编辑和评估 Skills，把它们自身的行为模式固化成可复用的能力。

Skills 是一个简单的概念，随之而来的格式也同样简单。这种简单性让组织、开发者和最终用户更容易构建定制化的智能体，并赋予它们新能力。

我们很期待看到大家用 Skills 做出什么。今天就从我们的 Skills [文档](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)和[示例代码集](https://github.com/anthropics/claude-cookbooks/tree/main/skills)开始吧。
---

## 致谢

作者：Barry Zhang、Keith Lazuka 和 Mahesh Murag，他们都很喜欢文件夹。特别感谢 Anthropic 内部众多推动、支持并构建 Skills 的同事。
