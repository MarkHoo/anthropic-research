---
title: "利用人类反馈的强化学习训练一个有用且无害的助手"
lang: zh
source: "https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback"
published: 2022-04-12
updated: 2026-09-28T03:21:42Z
categories: ["alignment"]
tags: ["Alignment", "Training", "Scaling laws", "Benchmarks"]
---

# 利用人类反馈的强化学习训练一个有用且无害的助手

> 发布时间：2022-04-12 ｜ 分类：对齐

> 原文：[https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)

### 摘要

我们应用偏好建模和基于人类反馈的强化学习技术来微调语言模型，使其能够成为有用且无害的助手。我们发现这种对齐训练几乎提高了所有自然语言处理评估中的性能，并且与Python编程和摘要等专业技能的训练完全兼容。我们探索了一种迭代在线训练模式，其中偏好模型和强化学习策略每周根据新的人类反馈数据进行更新，从而有效改善我们的数据集和模型。最后，我们研究了强化学习反馈训练的鲁棒性，并发现强化学习奖励与策略与其初始化之间的KL散度平方根之间存在近似线性关系。 除了主要结果之外，我们还对校准、竞争目标以及OOD检测的使用进行了边缘分析；将我们的模型与人类作者进行了比较；并提供了使用近期相关工作中出现的提示的模型样本。
