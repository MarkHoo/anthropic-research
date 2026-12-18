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

**摘要：** 一个玩具模型被证明是一个出人意料地丰富的过拟合案例研究。

> 原文：[https://www.anthropic.com/research/superposition-memorization-and-double-descent](https://www.anthropic.com/research/superposition-memorization-and-double-descent)

### 摘要

在一篇[近期的论文](https://transformer-circuits.pub/2022/toy_model/index.html)$69

- 过拟合对应于在叠加中存储数据点，而非特征。
- 根据数据集规模，我们的模型分为两种不同的状态：过拟合状态（以在叠加中存储数据点为特征）和泛化状态（以在叠加中存储特征为特征）。
- 当模型在这两种状态之间过渡时，我们观察到了双重下降现象。
