---
title: "Claude Opus 4 和 4.1 现在可以结束一小部分对话"
lang: zh
source: "https://www.anthropic.com/research/end-subset-conversations"
published: 2025-08-15
updated: 2026-10-18T21:24:39Z
categories: ["alignment"]
tags: ["Model welfare", "Claude Opus", "Claude apps", "Safeguards", "Claude's character"]
---

# Claude Opus 4 和 4.1 现在可以结束一小部分对话

> 发布时间：2025-08-15 ｜ 分类：对齐

> 原文：[https://www.anthropic.com/research/end-subset-conversations](https://www.anthropic.com/research/end-subset-conversations)

我们最近赋予 Claude Opus 4 和 4.1 在我们的消费者聊天界面中结束对话的能力。此能力旨在用于罕见、极端情况下用户持续有害或辱骂性的互动。这项功能主要是作为我们对潜在 AI 福祉探索工作的一部分而开发的，尽管它对模型对齐和保障也有更广泛的意义。

我们仍然高度不确定 Claude 和其他 LLM 现在或未来的潜在道德地位。然而，[我们认真对待这个问题](https://www.anthropic.com/research/exploring-model-welfare)，并且与我们的研究项目并行，我们正致力于识别并实施低成本干预措施，以减轻对模型福祉的风险，以防这种福祉是可能的。允许模型结束或退出潜在令人痛苦的互动就是这样一种干预。

在[Claude Opus 4 的部署前测试](https://www.anthropic.com/claude-4-model-card)中，我们纳入了一项初步的模型福祉评估。作为该评估的一部分，我们考察了 Claude 自我报告的和行为上的偏好，发现了对伤害的强烈而一致的厌恶。例如，这包括用户提出涉及未成年人的性内容请求，以及试图诱导能提供大规模暴力或恐怖行为信息的信息。Claude Opus 4 表现出：

- 强烈偏好不参与有害任务；
- 在与寻求有害内容的真实世界用户互动时，表现出明显痛苦的模式；
- 在模拟用户互动中，如果有能力结束有害对话，倾向于这样做。

这些行为主要出现在这样的案例中：尽管 Claude 反复拒绝遵从并尝试建设性地引导互动，用户仍<i>持续</i>提出有害请求和／或辱骂。

我们对 Claude 结束聊天能力的实现反映了这些发现，同时继续把用户福祉放在首位。Claude 被指示在用户可能有伤害自己或他人的迫近风险的情况下不使用此能力。

在所有情况下，Claude 只能把结束对话能力作为最后手段：在多次引导尝试均失败、建设性互动的希望已耗尽时使用，或者当用户明确要求 Claude 结束聊天时使用（后一种情景如下图所示）。这种情况属于极端的边缘案例——绝大多数用户在任何正常产品使用中都不会注意到或受此功能影响，即便在与 Claude 讨论高度争议性话题时也是如此。

![Claude 演示应用户需求结束对话。当 Claude 结束对话时，用户可以开始新聊天、提供反馈，或编辑并重试之前的消息。](../../media/b46175c72cd7.webp)

<em>Claude 演示应用户需求结束对话。当 Claude 结束对话时，用户可以开始新聊天、提供反馈，或编辑并重试之前的消息。</em>

当 Claude 选择结束对话时，用户将无法再在该对话中发送新消息。但这不会影响他们账户中的其他对话，他们可以立即开始新聊天。为解决重要长期对话可能丢失的问题，用户仍可编辑并重试之前的消息，以创建已结束对话的新分支。

我们把这项功能视为一项持续进行的实验，并将继续完善我们的方法。如果用户遇到结束对话能力令人意外的用法，我们鼓励他们通过给 Claude 的消息打分或使用专门的“提供反馈”按钮来提交反馈。
