---
title: "Superposition, memorization, and double descent"
lang: zh
source: "https://www.anthropic.com/research/superposition-memorization-and-double-descent"
published: 2023-01-05
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training", "Scaling laws"]
---

# Superposition, memorization, and double descent

> 发布时间：2023-01-05 ｜ 分类：可解释性

**摘要：** A toy model proves to be a surprisingly rich case study for overfitting.

> 原文：[https://www.anthropic.com/research/superposition-memorization-and-double-descent](https://www.anthropic.com/research/superposition-memorization-and-double-descent)

### 摘要

In a [recent paper](https://transformer-circuits.pub/2022/toy_model/index.html)$69

- Overfitting corresponds to storing data points, rather than features, in superposition.
- Depending on dataset size, our models fall into two different regimes: an overfitting regime (characterized by storing data points in superposition), and a generalizing regime (characterized by storing features in superposition).
- We observe double descent as the model transitions between these regimes.
