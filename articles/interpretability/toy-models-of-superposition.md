---
title: "叠加的玩具模型"
lang: zh
source: "https://www.anthropic.com/research/toy-models-of-superposition"
published: 2022-09-14
updated: 2026-09-28T03:21:43Z
categories: ["interpretability"]
tags: ["Interpretability", "Training"]
---

# 叠加的玩具模型

> 发布时间：2022-09-14 ｜ 分类：可解释性

**摘要：** 在本文中，我们用玩具模型研究模型如何以及何时表示比其维度更多的特征。

> 原文：[https://www.anthropic.com/research/toy-models-of-superposition](https://www.anthropic.com/research/toy-models-of-superposition)

#### 摘要

在本文中，我们使用玩具模型——在合成数据上训练、具有稀疏输入特征的小型 ReLU 网络——来研究模型如何以及何时表示比其维度更多的特征。我们称这种现象为叠加。当特征稀疏时，叠加允许超越线性模型所能做到的压缩，代价是需要非线性滤波的“干扰”。
