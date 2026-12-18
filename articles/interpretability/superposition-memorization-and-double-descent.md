---
title: "叠加、记忆与双重下降"
lang: zh
source: "https://www.anthropic.com/research/superposition-memorization-and-double-descent"
published: 2023-01-05
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training", "Scaling laws"]
---

# 叠加、记忆与双重下降

> 发布时间：2023-01-05 ｜ 分类：可解释性

**摘要：** 一个简单的模型成为过度拟合的丰富案例研究。

> 原文：[https://www.anthropic.com/research/superposition-memorization-and-double-descent](https://www.anthropic.com/research/superposition-memorization-and-double-descent)

### 摘要

在一篇[最近的论文中](https://transformer-circuits.pub/2022/toy_model/index.html)售价$69

- 过度拟合意味着在叠加中存储数据点而非特征。
- 根据数据集大小，我们的模型分为两种不同的状态：过度拟合状态（以在叠加中存储数据点为特征）和泛化状态（以在叠加中存储特征为特征）。
- 我们观察到在模型这两种状态之间转换时会出现双重下降现象。
