---
title: "Transformer 残差流中的特权基"
lang: zh
source: "https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream"
published: 2023-03-16
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training"]
---

# Transformer 残差流中的特权基

> 发布时间：2023-03-16 ｜ 分类：可解释性

**摘要：** 我们对 Transformer 架构的数学理论表明，残差流中的各个坐标不应具有特殊意义。近期工作表明，这一观察在实践中是错误的。我们研究了这一现象，并初步得出结论：Adam 优化器中逐维度的归一化器应为这一效应负责。

> 原文：[https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)

### 摘要

我们对 Transformer 架构的数学理论表明，残差流中的各个坐标不应具有特殊意义（也就是说，基方向在某种意义上应当是“任意的”，且不比随机方向更可能编码信息）。近期工作表明，这一观察在实践中是错误的。我们研究了这一现象，并初步得出结论：Adam 优化器中逐维度的归一化器应为这一效应负责。

我们考察了 Transformer 中另外两个明显的基依赖来源：层归一化，以及有限精度浮点计算。我们确信地排除了它们是所观察到的基对齐的来源。
