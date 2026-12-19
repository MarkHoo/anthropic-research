---
title: "推出面向开源软件的选择加入式漏洞发现服务"
lang: zh
source: "https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source"
published: 2026-10-08
updated: 2026-10-23T20:56:19Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Open source", "Beneficial Deployments", "Coding", "Access"]
---

# 推出面向开源软件的选择加入式漏洞发现服务

> 发布时间：2026-10-08 ｜ 分类：前沿红队

**摘要：** 我们正在提供 OSS Scanner——一个面向开源生态、选择加入式的漏洞扫描器，其设计借鉴了我们在 Project Glasswing 期间使用 Claude 发现漏洞的经验。

> 原文：[https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source)

<i>我们正在推出</i><i>[OSS Scanner](https://red.anthropic.com/oss-scanner)</i><i>，一个面向开源生态、选择加入式的漏洞扫描器，其设计借鉴了我们在</i><i>[Project Glasswing](https://www.anthropic.com/glasswing)</i><i>期间使用 Claude 发现漏洞的经验。加入的项目将由我们最强的模型进行彻底、定期的安全扫描，完全免费。</i>

语言模型在[发现漏洞](https://www.anthropic.com/research/mythos-preview)方面的能力进步迅速，我们在这个博客上已[广泛报道](https://www.anthropic.com/research/zero-days)过。在 [CyberGym](https://arxiv.org/abs/2506.02548)（一个学术漏洞发现基准）上，LLM 已从去年年初发现不到 20% 的漏洞，提升到今年发现超过 85%。因此，开源维护者从[主要收到 LLM 的垃圾内容](https://daniel.haxx.se/blog/2025/07/14/death-by-a-thousand-slops/)，转变为收到[高质量的 bug 报告](https://lore.kernel.org/linux-media/CAHk-=wi4zC+Ze8e+p3tMv8TtG_80KzsZ1syL9anBtmEh5Z40vg@mail.gmail.com/)。

在过去六个月里，我们用最新的模型扫描了世界上一些最重要软件项目中的漏洞。我们发现了[超过 29,000 个候选漏洞](https://red.anthropic.com/2026/cvd/)，但只能人工审查和分类其中约 6,000 个。虽然 6,000 个漏洞已相当可观，但我们仍受限于验证这些发现的人力。

我们正致力于扩大漏洞披露的规模。与此同时，越来越频繁地，收到我们首批报告的维护者只是要求我们批量提交所有未经验证的报告及建议的补丁：迄今为止，在维护者要求收到我们拥有的全部内容（即便未经验证）后，我们已直接向他们发送了近 5,000 份报告。由于漏洞利用现在可以[在几分钟内](https://www.anthropic.com/research/n-days)被开发出来，能更快发现并处理漏洞的项目，就能更好地保护其软件免受那些竞相寻找并利用相同弱点的攻击者侵害。

我们将继续通过现有的[协同漏洞披露（CVD）流程](https://www.anthropic.com/coordinated-vulnerability-disclosure)人工披露经人工验证的漏洞报告，尤其是针对没有资源自行分类报告的项目。但我们现在也为那些希望在报告一出现就收到的人提供一个可选的快速通道。

## 我们的漏洞扫描器

受 [Google 的 OSS-Fuzz](https://google.github.io/oss-fuzz/)（一个用模糊测试扫描开源软件漏洞的项目）对开源生态积极影响的启发，我们推出 [OSS Scanner](https://red.anthropic.com/oss-scanner)，用我们最强的语言模型发现开源代码中的漏洞。虽然我们的通用代码扫描与修补产品 [Claude Security](https://claude.com/product/claude-security) 专注于帮助企业防御其系统，但 OSS Scanner 是向开源项目免费提供安全审计。

这个选择加入式漏洞扫描器的输出将完全由模型生成，无需人工审查或分类。这将实现更快、更频繁的扫描，但也意味着报告有可能不正确或无效。这些报告将由我们最强的模型（包括 Claude Mythos）生成，为开源项目提供最大的防御优势。

过去几周，我们与数十个开源项目一起验证这条流水线。这些初步披露包含数百份 bug 报告，其中包括多个我们可以串联起来、形成影响这些项目的未经身份验证的远程代码执行漏洞的漏洞。每份报告都包含一个自包含的复现器、对漏洞的解释（在可能的情况下包括用于确定 bug 何时引入的二分法），以及关于如何修复 bug 的候选补丁（如有）。我们现在把这项服务开放给更多开源项目。

以下是我们在测试 OSS Scanner 早期版本和原始模型输出时收到的一些反馈：

- “OSS Scanner 的发现中有异常高的比例揭示了 PostgreSQL 的缺陷。几份报告附带了我们几乎可以原样使用的修复，快速通道访问让我们能在最新问题进入正式发布前解决它们。”——Noah Misch，PostgreSQL
- “大约 18 个月前、Project Glasswing 之前的早期 AI 报告糟透了。我们从 Anthropic 收到的报告，包括原始模型输出在内，与人们提供的报告一样好，有时甚至更好。尤其当一份报告附带真实的漏洞利用时，对工程师来说基本上就大功告成了，因为你可以立即验证。”——Anton Arapov，OpenSSL Corporation
- “我们发现这些报告的信噪比很高：我们收到的 74 份报告中，除两份外全部有效，五份成为 CVE。附带补丁后，这些报告直接嵌入我们现有的流程来验证和修复问题。我们希望更多。”——Todd Ouska，wolfSSL
- “这些 bug 报告既彻底又清晰，对 HotCRP 复杂的权限模型有很强的理解，bug 优先级排序也很好。”——Eddie Kohler，HotCRP
- “我们使用所有可用的最先进工具来寻找问题并强化我们的产品——从而希望让世界更安全一点。OSS Scanner 帮助我们在 curl 中发现了多个值得解决的问题，包括近几年报告的最严重的 curl 漏洞之一。”——Daniel Stenberg，curl

为验证 OSS Scanner 的一个早期版本，我们请审查我们 CVD 发现的专家渗透测试人员，检查来自扫描器的、跨 48 个项目的 97 个关键和高严重级别漏洞。其中 85 个（88%）达到了我们 CVD 流程的标准。其余 12 个中，11 个是真实但重复的已知问题或扫描中的其他发现，只有一个无效，即“误报”。此后我们已把许多这样的发现发送给维护者，他们很少告诉我们某个高危或严重发现无效，这与[我们之前的开源工作](https://red.anthropic.com/2026/cvd/)一致。一些人告诉我们严重级别可能被夸大，或者扫描器误解了项目的威胁模型。我们不能保证扫描器完美，但我们会根据维护者反馈和模型进步持续改进系统。

## 开始使用

符合条件项目的核心维护者可以通过向[这个 GitHub 仓库](https://github.com/anthropics/oss-scanner)按照标准项目模板提交 PR 来注册，更多指导见[我们的扩展 FAQ](https://red.anthropic.com/oss-scanner)。项目是否符合条件基于与 OSS-Fuzz 类似的一组标准：简而言之，项目应对“基础设施和用户安全有关键影响”，我们将逐案决定。

<i>无论 OSS Scanner 是否适合你，我们新的</i><i>[网络验证项目](https://www.anthropic.com/news/cyber-verification-program)</i><i>为符合条件的安全专业人士提供先进网络能力和更少阻拦的分类器。</i><i>[Claude for OSS](https://claude.com/contact-sales/claude-for-oss)</i><i>提供免费的 Claude Max 20x 订阅，帮助修复漏洞并改进 OSS 项目。</i>
