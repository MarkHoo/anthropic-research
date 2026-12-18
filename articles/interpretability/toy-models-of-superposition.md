---
title: "Toy models of superposition"
lang: zh
source: "https://www.anthropic.com/research/toy-models-of-superposition"
published: 2022-09-14
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training"]
---

# Toy models of superposition

> 发布时间：2022-09-14 ｜ 分类：可解释性

**摘要：** In this paper, we use toy models to investigate how and when models represent more features than they have dimensions.

> 原文：[https://www.anthropic.com/research/toy-models-of-superposition](https://www.anthropic.com/research/toy-models-of-superposition)

#### 摘要

In this paper, we use toy models — small ReLU networks trained on synthetic data with sparse input features — to investigate how and when models represent more features than they have dimensions. We call this phenomenon superposition. When features are sparse, superposition allows compression beyond what a linear model would do, at the cost of "interference" that requires nonlinear filtering.
