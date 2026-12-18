---
title: "变压器残差流中的特权基础"
lang: zh
source: "https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream"
published: 2023-03-16
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training"]
---

# 变压器残差流中的特权基础

> 发布时间：2023-03-16 ｜ 分类：可解释性

**摘要：** 我们对Transformer架构的数学理论表明，残差流中的各个坐标不应具有特殊意义。但最近的研究表明，实际上这种观察是错误的。我们研究了这一现象，并初步认为Adam优化器中的每维度归一化器导致了这一效果。

> 原文：[https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)

### 摘要

我们对Transformer架构的数学理论表明，残差流中的单个坐标不应具有特殊意义（即，基础方向在某种意义上是“任意”的，其编码信息的可能性并不比随机方向更高）。但最近的研究表明，这一观察在实践中是错误的。我们研究了这一现象，并初步得出结论：Adam优化器中的每个维度归一化器导致了这种效应。

我们进一步探讨了Transformer中基础依赖性的另外两个明显来源：层归一化和有限精度浮点计算。我们有信心认为这些因素不是观察到的基础对齐现象的起因。
