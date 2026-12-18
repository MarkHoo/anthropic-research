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

**摘要：** 在本文中，我们使用玩具模型来研究模型如何以及何时表示比其维度更多的特征。

> 原文：[https://www.anthropic.com/research/toy-models-of-superposition](https://www.anthropic.com/research/toy-models-of-superposition)

#### 摘要

在本文中，我们使用玩具模型——在具有稀疏输入特征的合成数据上训练的小型ReLU网络——来研究模型如何以及何时能够表示比其维度更多的特征。我们将这种现象称为叠加效应。当特征稀疏时，叠加效应允许进行超越线性模型的压缩，但代价是需要非线性滤波的“干扰”。
