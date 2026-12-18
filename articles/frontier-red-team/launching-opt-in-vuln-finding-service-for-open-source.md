---
title: "为开源软件推出自愿参与漏洞检测服务"
lang: zh
source: "https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source"
published: 2026-10-08
updated: 2026-10-23T20:56:19Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Open source", "Beneficial Deployments", "Coding", "Access"]
---

# 为开源软件推出自愿参与漏洞检测服务

> 发布时间：2026-10-08 ｜ 分类：前沿红队

**摘要：** 我们正在推出OSS Scanner，这是一个针对开源生态系统的自愿参与漏洞扫描工具，其设计基于我们在Claude使用过程中发现漏洞的经验，这些经验来自*Project Glasswing*项目。

> 原文：[https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source)

*我们正在推出**[OSS Scanner](https://red.anthropic.com/oss-scanner)**，这是一个针对开源生态系统的自愿参与漏洞扫描工具，其设计基于我们在Claude使用过程中发现漏洞的经验，这些经验来自**[Project Glasswing](https://www.anthropic.com/glasswing)**项目。加入该服务的项目将免费获得我们最强大的模型进行的全面、定期安全扫描。*

语言模型在发现漏洞的能力上取得了迅速进步，正如我们在本博客中多次报道的那样。在[CyberGym](https://arxiv.org/abs/2506.02548)这一学术漏洞检测基准测试中，语言模型从去年初发现不到20%的漏洞，到今年已能发现超过85%的漏洞。因此，开源维护者从收到语言模型产生的[大部分无用的内容](https://daniel.haxx.se/blog/2025/07/14/death-by-a-thousand-slops/)，转变为收到[高质量的漏洞报告](https://lore.kernel.org/linux-media/CAHk-=wi4zC+Ze8e+p3tMv8TtG_80KzsZ1syL9anBtmEh5Z40vg@mail.g Gmail.com/)。

在过去六个月中，我们使用了最新模型来扫描一些世界上最重要的软件项目中的漏洞。我们发现了超过29,000个潜在漏洞，但只能手动审查并分类大约6,000个。尽管6,000个漏洞数量相当可观，但我们的人力资源在验证这些发现方面仍然有限。

我们正在努力扩大漏洞披露的范围。同时，随着频率的增加，收到我们首次报告的维护者会直接要求我们批量发送所有未经验证的报告及建议的修复方案。到目前为止，我们已经在维护者请求接收我们所有的报告后，直接将近5,000份报告发送给他们——即使这些报告尚未经过验证。由于利用漏洞现在可以在[几分钟内](https://www.anthropic.com/research/n-days)完成，能够更快发现并解决漏洞的项目就能更好地保护其软件免受那些急于寻找和利用相同漏洞的攻击者的侵害。

我们将继续通过现有的[协调式漏洞披露流程](https://www.anthropic.com/coordinated-vulnerability-disclosure)手动公开经过人工验证的漏洞报告，尤其是对于那些没有资源自行处理报告的项目。但现在我们为那些希望尽快获得漏洞报告的人提供了可选的快速通道服务。

## 我们的漏洞扫描器

受到[谷歌的OSS-Fuzz](https://google.github.io/oss-fuzz/)对开源生态系统产生的积极影响所启发——该项目使用模糊测试技术扫描开源软件中的漏洞，我们推出了[OSS Scanner](https://red.anthropic.com/oss-scanner)，利用我们最强大的语言模型来查找开源代码中的漏洞。虽然我们的通用代码扫描和补丁产品[Claude Security](https://claude.com/product/claude-security)专注于帮助企业保护其系统，但OSS Scanner为开源项目提供免费的安全审计服务。

此自愿漏洞扫描器的输出结果完全由模型生成，无需人工审核或分类处理。这将使扫描更加快速且频繁，但也可能导致报告不准确或无效。这些报告将由我们最强大的模型（包括Claude Mythos）生成，为开源项目提供最大的防御优势。

我们在过去的几周里通过数十个开源项目验证了这一流程。这些初步报告包含了数百份错误报告，其中包括多种漏洞，我们能够将这些漏洞与未经过认证的远程代码执行攻击联系起来，这些攻击影响了这些项目。每份报告都包含独立的复现程序、漏洞说明（包括二分法以确定漏洞出现的时间，如可能的话），以及修复漏洞的候选补丁（如有）。我们现在正在将这项服务提供给更多的开源项目。

我们在测试 OSS Scanner 早期版本和我们的原始模型输出时收到的一些反馈：

- “OSS Scanner的报告中异常高比例揭示了PostgreSQL的缺陷。一些报告附带了我们可以立即使用的修复方案，而快速访问功能让我们能够在最新问题发布前就处理掉它们。”——Noah Misch, PostgreSQL
- “大约18个月前，在Glasswing项目之前，早期的AI报告非常糟糕。来自Anthropic 的報告，包括原始模型输出，质量与我们从其他人那里得到的相当甚至更好。特别是当报告附有实际漏洞时，对于工程师来说基本就完成了工作，因为可以立即验证。”——Anton Arapov, OpenSSL Corporation
- “我们发现这些报告的可靠性很高：我们收到的74份报告中，除了两份外都是有效的，其中五份成为了CVE。附带补丁后，这些报告可以直接纳入我们的现有流程来验证和修复问题。我们希望能收到更多这样的报告。”——Todd Ouska, wolfSSL
- “漏洞报告详细且清晰，对 HotCRP 复杂的权限模型有深刻的理解，并且漏洞优先级划分得当。”——Eddie Kohler，HotCRP
- “我们使用所有先进的工具来寻找问题并改进产品——希望这样能让世界稍微更安全一些。OSS Scanner 帮助我们发现了 curl 中的多个需要解决的问题，其中包括近年来报告的最严重的 curl 漏洞之一。”——Daniel Stenberg，curl

为了验证OSS Scanner的早期版本，我们请了负责审查我们CVD结果的专业渗透测试人员，对48个项目中的97个关键和高严重性的漏洞进行了检查。其中，85个（88%）符合我们的CVD标准。在剩下的12个中，11个是真实但重复已知的问题或其他扫描结果，只有1个无效，即“假阳性”。此后，我们将这些发现很多发给了维护者，他们很少告诉我们某个高或关键发现是无效的，这与[我们之前的开源工作](https://red.anthropic.com/2026/cvd/)一致。有些人告诉我们严重程度评级可能被高估，或者扫描器误解了项目的威胁模型。我们无法保证扫描器会完全完美，但我们将根据维护者的反馈以及模型的改进继续优化该系统。

## 开始使用

符合资格的项目的核心维护者可以通过按照标准项目模板向[此 GitHub 仓库](https://github.com/anthropics/oss-scanner)提交 PR 来注册，并在[我们的扩展常见问题解答](https://red.anthropic.com/oss-scanner)中获得额外指导。项目的资格依据与 OSS-Fuzz 使用的类似标准：简而言之，项目应对“基础设施和用户安全产生关键影响”，我们将逐案进行决策。

*无论 OSS Scanner 是否适合您，我们的新**[网络验证计划](https://www.anthropic.com/news/cyber-verification-program)**为符合条件的安全专业人员提供先进的网络安全能力和减少阻塞的分类器功能。**[Claude for OSS](https://claude.com/contact-sales/claude-for-oss)**提供免费的 Claude Max 20x 订阅服务，以帮助修复漏洞并改善 OSS 项目。*
