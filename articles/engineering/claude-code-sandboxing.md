---
title: "超越权限弹窗：让 Claude Code 更安全、更自主"
lang: zh
source: "https://www.anthropic.com/research/claude-code-sandboxing"
published: 2025-10-20
updated: 2026-10-18T21:26:55Z
categories: ["engineering"]
tags: ["Claude Code", "Cybersecurity", "Agents", "Safeguards", "Open source"]
---

# 超越权限弹窗：让 Claude Code 更安全、更自主

> 发布时间：2025-10-20 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/claude-code-sandboxing](https://www.anthropic.com/research/claude-code-sandboxing)

在 [Claude Code](https://www.claude.com/product/claude-code) 中，Claude 与你并肩编写、测试和调试代码，浏览代码库、编辑多个文件、运行命令来验证自己的工作。把对代码库和文件如此大的访问权交给 Claude 会带来风险，在提示注入的情形下尤其如此。

为帮助解决这一点，我们在 Claude Code 中引入了两项基于沙箱构建的新功能，二者都旨在为开发者提供更安全的工作场所，同时让 Claude 能更自主地运行、减少权限弹窗。在内部使用中，我们发现沙箱能安全地减少 84% 的权限弹窗。通过划定 Claude 可自由工作的既定边界，它们同时提升了安全性与能动性。

## 保障 Claude Code 用户的安全

Claude Code 采用基于权限的模型：默认是只读的，也就是说在做出修改或运行任何命令之前都会请求许可。这里有一些例外：我们会自动放行 echo 或 cat 之类的安全命令，但多数操作仍需显式批准。

不停地点「批准」会拖慢开发节奏，还可能导致「审批疲劳」——用户也许不再仔细看自己在批准什么，反而让开发更不安全。

为解决这一点，我们为 Claude Code 推出了沙箱。

## 沙箱：更安全也更自主的做法

沙箱划出预先定义的边界，让 Claude 能在其中更自由地工作，而不必为每个动作请求许可。启用沙箱后，权限弹窗大幅减少，安全性反而提高。

我们的沙箱方案构建在操作系统级特性之上，用以实现两道边界：

1. <b>文件系统隔离</b>，<b> </b>确保 Claude 只能访问或修改特定目录。这对防止被提示注入的 Claude 修改敏感系统文件尤其重要。
1. <b>网络隔离</b>，<b> </b>确保 Claude 只能连接到获批的服务器。这可防止被提示注入的 Claude 泄露敏感信息或下载恶意软件。

值得注意的是，有效的沙箱<i>同时</i>需要文件系统隔离和网络隔离。没有网络隔离，失陷的智能体可能把 SSH 密钥之类的敏感文件外传；没有文件系统隔离，失陷的智能体很容易逃出沙箱并获得网络访问。正是两者并用，我们才能为 Claude Code 用户提供更安全、更快捷的智能体体验。

### Claude Code 中的两项新沙箱功能

#### 沙箱化 bash 工具：无需权限弹窗的安全 bash 执行

我们推出[一套新的沙箱运行时](https://docs.claude.com/en/docs/claude-code/sandboxing)，以研究预览版 beta 形式提供，让你精确定义智能体可访问哪些目录和网络主机，而无需承担启动和管理容器的开销。它可用于沙箱化任意进程、智能体和 MCP 服务器，也以[开源研究预览版](https://github.com/anthropic-experimental/sandbox-runtime)形式提供。

在 Claude Code 中，我们用这套运行时来沙箱化 bash 工具，让 Claude 能在你所设定的界限内运行命令。在安全沙箱内部，Claude 可以更自主地运行，安全地执行命令而无需权限弹窗。如果 Claude 试图访问沙箱<i>之外</i>的东西，你会立刻收到通知，并可自行决定是否放行。

我们把它构建在 [Linux bubblewrap](https://github.com/containers/bubblewrap)、MacOS seatbelt 等操作系统级原语之上，以便在 OS 层面强制这些限制。它们覆盖的不只是 Claude Code 的直接交互，也包括命令派生出的任何脚本、程序或子进程。如上所述，这套沙箱同时强制两点：

1. <b>文件系统隔离， </b>允许读写当前工作目录，但阻止修改该目录之外的任何文件。
1. <b>网络隔离， </b>只允许通过一个连接到沙箱外代理服务器的 unix 域套接字访问互联网。该代理服务器强制限制进程可连接的域名，并处理对新请求域名的用户确认。若你想要进一步提级的安全，我们还支持自定义这个代理，对出向流量强制任意规则。

两个组件都可配置：你可以轻松选择允许或禁止特定文件路径或域名。

![Claude Code 的沙箱架构用文件系统与网络控制隔离代码执行，自动放行安全操作、拦截恶意操作，只在必要时请求许可。](../../media/96382f04a82b.webp)

<em>Claude Code 的沙箱架构用文件系统与网络控制隔离代码执行，自动放行安全操作、拦截恶意操作，只在必要时请求许可。</em>

沙箱确保即便一次提示注入得逞，也会被完全隔离，无法影响用户整体安全。这样，一个失陷的 Claude Code 既偷不走你的 SSH 密钥，也无法回连攻击者的服务器。

要开始使用这项功能，在 Claude Code 里运行 /sandbox，并查看关于我们安全模型的[更多技术细节](https://docs.claude.com/en/docs/claude-code/sandboxing)。

为方便其他团队构建更安全的智能体，我们已把这项功能[开源](https://github.com/anthropic-experimental/sandbox-runtime)。我们认为其他人也该考虑把这项技术用于自己的智能体，以提升其安全态势。

#### 网页版 Claude Code：在云端安全地运行 Claude Code

今天我们还发布了[网页版 Claude Code](https://docs.claude.com/en/docs/claude-code/claude-code-on-the-web)，让用户能在云端隔离沙箱中运行 Claude Code。网页版把每个 Claude Code 会话放在独立的隔离沙箱里执行，在其中以安全可靠的方式拥有对其服务器的完整访问权。我们设计这套沙箱时，确保敏感凭据（如 git 凭据或签名密钥）绝不与 Claude Code 同处沙箱内。这样一来，即便沙箱里运行的代码失陷，用户也不会受到进一步伤害。

网页版 Claude Code 使用一个自定义代理服务，透明地处理所有 git 交互。沙箱内部，git 客户端用一份定制的、限定作用域的凭据向该服务认证；代理核验这份凭据以及 git 交互的内容（例如确保只推送到配置的分支），随后附上正确的认证令牌，再把请求发给 GitHub。

![Claude Code 的 Git 集成把命令路由经一个安全代理，由它校验认证令牌、分支名和仓库目的地——既允许安全的版本控制工作流，又阻止未授权的推送。](../../media/3cf7e23bea19.webp)

<em>Claude Code 的 Git 集成把命令路由经一个安全代理，由它校验认证令牌、分支名和仓库目的地——既允许安全的版本控制工作流，又阻止未授权的推送。</em>

## 开始使用

新的沙箱化 bash 工具与网页版 Claude Code，为用 Claude 做工程工作的开发者在安全性和生产力两方面都带来了显著提升。

开始使用这些工具：

1. 在 Claude 中运行 `/sandbox`，并查看我们关于如何配置这套沙箱的[文档](https://docs.claude.com/en/docs/claude-code/sandboxing)。
1. 前往 [claude.com/code](http://claude.ai/code) 试用网页版 Claude Code。

或者，如果你在构建自己的智能体，看看我们[开源的沙箱代码](https://github.com/anthropic-experimental/sandbox-runtime)，并考虑把它集成进你的工作。我们期待看到你做出什么。

想进一步了解网页版 Claude Code，请查看我们的[发布博文](https://www.anthropic.com/news/claude-code-on-the-web)。
---

## 致谢

本文由 David Dworken 与 Oliver Weller-Davies 撰写，Meaghan Choi、Catherine Wu、Molly Vorwerck、Alex Isken、Kier Bradwell、Kevin Garcia 亦有贡献。
