---
title: "Privileged bases in the transformer residual stream"
lang: zh
source: "https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream"
published: 2023-03-16
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training"]
---

# Privileged bases in the transformer residual stream

> 发布时间：2023-03-16 ｜ 分类：可解释性

**摘要：** Our mathematical theories of the Transformer architecture suggest that individual coordinates in the residual stream should have no special significance. Recent work has shown that this observation is false in practice. We investigate this phenomenon and provisionally conclude that the per-dimension normalizers in the Adam optimizer are to blame for the effect.

> 原文：[https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)

### 摘要

Our mathematical theories of the Transformer architecture suggest that individual coordinates in the residual stream should have no special significance (that is, the basis directions should be in some sense "arbitrary" and no more likely to encode information than random directions). Recent work has shown that this observation is false in practice. We investigate this phenomenon and provisionally conclude that the per-dimension normalizers in the Adam optimizer are to blame for the effect.

We explore two other obvious sources of basis dependency in a Transformer: Layer normalization, and finite-precision floating-point calculations. We confidently rule these out as being the source of the observed basis-alignment.
