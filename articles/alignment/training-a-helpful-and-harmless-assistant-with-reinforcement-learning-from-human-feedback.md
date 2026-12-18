---
title: "用人类反馈强化学习训练有用且无害的助手"
lang: zh
source: "https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback"
published: 2022-04-12
updated: 2026-09-28T03:21:42Z
categories: ["alignment"]
tags: ["Alignment", "Training", "Scaling laws", "Benchmarks"]
---

# 用人类反馈强化学习训练有用且无害的助手

> 发布时间：2022-04-12 ｜ 分类：对齐

> 原文：[https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)

### 摘要

我们运用偏好建模与人类反馈强化学习（RLHF）对语言模型进行微调，使其成为有用且无害的助手。我们发现，这种对齐训练几乎能提升所有自然语言处理（NLP）评测上的表现，并且与 Python 编程、摘要等专项技能训练完全兼容。我们探索了一种迭代式在线训练模式：偏好模型与强化学习策略每周依据新的人类反馈数据更新一次，从而高效改进我们的数据集和模型。最后，我们考察了 RLHF 训练的鲁棒性，发现强化学习奖励与策略相对其初始状态的 KL 散度的平方根之间近似呈线性关系。除主要结果外，我们还围绕校准、相互竞争的目标以及 OOD（分布外）检测的使用展开了辅助分析，将我们的模型与人类作者进行了比较，并用近期相关工作中出现的提示词给出了模型生成的样例。
