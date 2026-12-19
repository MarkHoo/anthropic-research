---
title: "Claude 如何提升生物分子建模"
lang: zh
source: "https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling"
published: 2026-09-17
updated: 2026-11-13T22:37:05.592Z
categories: ["science"]
tags: ["Life sciences", "Discovery", "Open source", "Coding", "Partnerships", "Compute & energy"]
---

# Claude 如何提升生物分子建模

> 发布时间：2026-09-17 ｜ 分类：科学

**摘要：** Claude 让科学家用来预测和设计生物分子的开源模型变得更快、更省内存。Claude 在不到四周的时间里优化了其中 30 多个模型，平均提速约 4 倍。它还创造了一种低内存模式，可在单个 NVIDIA GPU 节点上准确预测超过 10,000 个 token 的生物分子系统（氨基酸、核苷酸，以及来自小分子和离子的原子）。

> 原文：[https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)

<i>在本文中，我们分享 Claude 如何让科学家用来预测和设计生物分子的开源模型变得更快、更省内存。Claude 在 </i>[<i>Claude Science，</i>](https://claude.com/product/claude-science)<i>中工作，不到四周就优化了其中 30 多个模型，平均提速约 4 倍。它还创造了一种低内存模式，可在单个 NVIDIA GPU 节点上准确预测超过 10,000 个 token 的生物分子系统（氨基酸、核苷酸，以及来自小分子和离子的原子）。我们将开源全部优化后的代码，并宣布与 Adaptyv Bio 联合发起一项蛋白质设计竞赛，提供最高 100 万美元的 Claude 额度支持，以及 5,000 多个设计方案的湿实验验证。</i>

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/bb0866da1609.mp4"></video>

近期，我们[分享了成果](https://www.anthropic.com/research/Claude-accelerates-protein-design)，展示 Claude 通过专家级的编排、调用开源蛋白质设计与结构预测模型，设计<i>从头</i>蛋白质结合物的能力。<i>从头设计的</i>结合物是小型的计算设计蛋白，能紧密附着在特定目标分子上，以激活它、阻断它，或向它递送某些物质。

尽管这展示了 AI 的科学能力、是推进药物发现的早期一步，但它消耗的资源远超绝大多数蛋白质设计者所能获得。我们允许 Claude 在 AI 基础设施平台 Modal 上为每个靶点最多花费 10,000 美元，大致相当于 2,500 个 NVIDIA H100 GPU 小时。

为了让这类研究更易获得，我们开始探索推理优化，以便更高效地运行这些模型。作为这些优化的早期成果，[Claude Mythos 5.1](https://www.anthropic.com/claude-fable-and-mythos-5-1) 加速了 7 个开源生物学模型，使其运行速度最高提升 2.5 倍。

在这里，我们给出新结果：一个内部的通用研究模型如何优化 30 多个为各类生物学任务训练的深度学习模型，涵盖结构预测与蛋白质设计，以及基因组学和蛋白质语言模型。平均而言，Claude 能在仅损失极少精度的前提下把这类任务提速约 4 倍；在输出完全一致的情况下也能提速近 2 倍。Claude 还改善了这些模型的内存利用，使预测前所未有规模的生物分子系统成为可能。把这些结果与此前智能体化蛋白质设计方法的简化结合起来，我们表明：Claude 能达到与先前报告相当的<i>计算机模拟 </i>表现，而所用 GPU 小时数少了两个数量级。

除蛋白质设计之外，这些专用生物学模型还被分子生物学家广泛使用，包括用于药物发现与开发。我们今天开源所有这些模型优化后的代码（[此处](https://github.com/anthropics/uplifting-biomolecular-modeling)），以便更广泛的社群使用。更多细节见我们的技术报告（[此处](https://assets.claude.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf)）。

为进一步支持社群，我们还与 Adaptyv Bio 联合发起蛋白质设计竞赛——该公司开创了[开放式蛋白质设计竞赛](https://proteinbase.com/competitions)。我们共同选定了 5 个处于当今能力前沿的挑战性问题。与 Adaptyv 一道，并得益于 Modal 与 Twist Bioscience 的慷慨支持，我们承诺提供最高 100 万美元的 Claude 额度和 25 万美元的 Modal 算力额度，以及 5,000 多个设计方案的湿实验验证。更多信息（[此处](https://proteinbase.com/competitions/anthropic-adaptyv-2026)）及（[在此申请](https://docs.google.com/forms/d/e/1FAIpQLSc0Hz1ZWYTt_wkn76ViVxDghmEhG_OeVEcj9YGHxLWqxF1kWw/viewform?usp=dialog)）。

## 加速蛋白质结构预测与设计模型

蛋白质结构预测，指的是仅凭氨基酸序列确定蛋白质三维结构的问题。而蛋白质设计，则是创造具有特定结构、功能或一组性质的蛋白质的过程。这些计算工具合在一起，让科学家能够探究关键的生物分子过程（例如癌症如何形成），并创造有用的分子（例如可能靶向这些癌症的药物）。

现代结构预测模型，如 AlphaFold3、OpenFold3 和 Boltz-2，把大量计算时间和内存花在两种操作上：三角注意力（triangle attention）与三角乘法（triangle multiplication），它们作用于 token 三元组。这些操作使建模生物分子系统的几何结构成为可能，但计算代价极高，因为其时间和内存开销都是立方的：系统规模翻倍，时间与内存用量增至 8 倍；增至三倍则是 27 倍。

编写 kernel（面向 GPU 等加速计算硬件的底层软件转换层）是降低这类开销的标准做法。鉴于其重要性，三角注意力和三角乘法一直是专门 kernel 开发工作的对象，先是 NVIDIA 的[cuEquivariance](https://github.com/nvidia/cuequivariance)，近期又有 NVIDIA 的[BioNeMo Inference Runtime](https://github.com/NVIDIA-BioNeMo/BioNeMo-Inference-Runtime)（BioNeMo-IR）。

在我们为结构预测模型优化推理的工作中，我们与 Claude 合作开发了 FlashPairformer——一组用于加速三角注意力与三角乘法的定制 kernel。它达到了新的最优水平，视模型配置而定，在三角注意力上平均比[领域标准](https://github.com/nvidia/cuequivariance)快 2.7–2.9 倍，在三角乘法上快 1.7–3.2 倍。

![我们与 Claude 合作开发了 FlashPairformer，这是一组加速三角注意力与三角乘法的定制 kernel——二者是支撑当前最优生物分子结构预测模型的 Pairformer 架构的主要组件。结果以[领域标准)(https://github.com/nvidia/cuequivariance)为基准报告。](../../media/f045e49d202e.webp)

<em>我们与 Claude 合作开发了 FlashPairformer，这是一组加速三角注意力与三角乘法的定制 kernel——二者是支撑当前最优生物分子结构预测模型的 Pairformer 架构的主要组件。结果以[领域标准](https://github.com/nvidia/cuequivariance)为基准报告。</em>

除了开发可迁移的 kernel，我们还让 Claude 逐个针对具体模型做更专门的优化。这些优化包括缓存重复计算的工作、把无效分支简化为其常量输出等改动。这些改进合起来把结构预测模型平均加速 4 倍；对每个模型，我们都确认 Claude 的加速版本没有影响下游任务（如结构预测）的表现。

通常，一支经验丰富的工程师团队要花数周才能为每个模型做出这类优化，而且工作往往无法在模型之间迁移。Claude 在 Anthropic 两位技术团队成员的监督下完成加速：他们熟悉生物分子建模，但此前没有推理优化或 kernel 工程经验；Claude 在不到四周内完成了 30 多个开源模型的加速，覆盖生物分子结构预测、蛋白质设计、蛋白质语言建模和基因组学。我们的结果表明，前沿 AI 模型将帮助该领域的其他人更快、更省力地构建科学工具。

![Claude 的优化加速了十多个生物分子结构预测模型，在精度仅极小下降的情况下平均提速约 4 倍，在输出完全一致时提速约 1.6 倍。注：ColabFold 1.6.3 同期发布的可选快速 kernel 尚未纳入此处的基准测试。](../../media/af3fa463682d.webp)

<em>Claude 的优化加速了十多个生物分子结构预测模型，在精度仅极小下降的情况下平均提速约 4 倍，在输出完全一致时提速约 1.6 倍。注：ColabFold 1.6.3 同期发布的可选快速 kernel 尚未纳入此处的基准测试。</em>

![Claude 的优化也加速了多个蛋白质设计模型，涵盖幻觉生成（hallucination）、结构生成与逆向折叠。这些模型依赖多种架构，包括 AlphaFold 类结构 transformer、扩散模型、流匹配和图神经网络。](../../media/f834a058da38.webp)

<em>Claude 的优化也加速了多个蛋白质设计模型，涵盖幻觉生成（hallucination）、结构生成与逆向折叠。这些模型依赖多种架构，包括 AlphaFold 类结构 transformer、扩散模型、流匹配和图神经网络。</em>

![在一组汇总的生物分子界面上，我们为结构预测开发的快速模式与默认设置在统计上无法区分。若预测界面的 DockQ 得分大于 0.23，我们视其为可接受。](../../media/cbb56ae8e761.webp)

<em>在一组汇总的生物分子界面上，我们为结构预测开发的快速模式与默认设置在统计上无法区分。若预测界面的 DockQ 得分大于 0.23，我们视其为可接受。</em>

## 让超大生物分子系统的建模成为可能

除了让这些蛋白质结构预测与设计模型更快，我们还交给 Claude 一项任务：降低建模大型分子机器所需的内存。细胞中的许多工作由这类系统完成，包括合成蛋白质的核糖体、为细胞供能的呼吸链复合体，以及帮助其他蛋白质折叠的分子伴侣。每个系统都由数十个组件构成，其功能取决于这些组件如何装配与相互作用。预测如此庞大系统的结构，通常需要大多数分子生物学家无法获得的大量计算资源，例如跨多个 GPU 节点的分布式推理。

Claude 创造了一种低内存的「Big」模式，可准确建模超过 10,000 个 token 的系统，并仅用一个 NVIDIA GPU 节点就成功完成超过 70,000 个 token 系统的推理——这在此前是无法完成的任务。用 Big 模式成功折叠的分子机器包括人线粒体复合体 I、TRiC 伴侣蛋白复合体、蛋白酶体和细菌核糖体，每一个都与实验测定的结构高度吻合。据我们所知，这些属于结构预测模型有史以来准确折叠过的最大结构之列：复合体 I 与 70S 核糖体各自包含超过 10,000 个 token，相比之下，[AlphaFold3](https://www.nature.com/articles/s41586-024-07487-w) 准确预测的 40S 核糖体由 7,663 个 token 组成。

![Claude 创造的低内存「Big」模式，让开源结构预测模型能在单个 NVIDIA GPU 节点上准确预测由超过 10,000 个 token 组成的生物分子系统，表明这些专用模型能够泛化到超出其训练上下文近 1.5 个数量级的规模。上三行展示预测准确的系统；最下一行展示预测不准确的。界面的 DockQ 得分至少为 0.23 时视为准确。](../../media/edc00f34db83.webp)

<em>Claude 创造的低内存「Big」模式，让开源结构预测模型能在单个 NVIDIA GPU 节点上准确预测由超过 10,000 个 token 组成的生物分子系统，表明这些专用模型能够泛化到超出其训练上下文近 1.5 个数量级的规模。上三行展示预测准确的系统；最下一行展示预测不准确的。界面的 DockQ 得分至少为 0.23 时视为准确。</em>

为测试 Claude 优化的极限，我们让 Claude 预测比以往任何成果都更大的结构。使用单个 8 卡 B300 节点，Claude 生成了完整病毒衣壳与蛋白质区室的预测，规模从超过 31,000 到超过 70,000 个 token 不等。这些系统比这些结构预测模型的训练上下文大近两个数量级，或许并不出人意料，它们没有被正确预测。不过，如今只需一个 NVIDIA B300 节点，这一规模推理的门槛已显著降低——这说明随着工具改进，研究者很快就能用计算方法建模越来越复杂的生物系统。

![「Big」模式让开源结构预测模型能在单个 NVIDIA B300 节点上以前所未有的规模成功运行推理。能力验证运行以单次主干传递（不回收循环）作为概念验证执行。预测结构发生坍缩，说明在超出训练上下文近两个数量级时缺乏泛化能力。](../../media/6ff737f958ee.webp)

<em>「Big」模式让开源结构预测模型能在单个 NVIDIA B300 节点上以前所未有的规模成功运行推理。能力验证运行以单次主干传递（不回收循环）作为概念验证执行。预测结构发生坍缩，说明在超出训练上下文近两个数量级时缺乏泛化能力。</em>

## Claude 高效设计<i>全新 </i>蛋白质结合物

在此前的蛋白质设计工作中，我们给 Claude 提供约 16,000 词的提示词，鼓励它使用子智能体，并允许在 24 小时内于 Modal 上为每个靶点最多花费 10,000 美元（约 2,500 个 NVIDIA H100 GPU 小时）。而在这里，我们只给单个 Claude 模型一块 NVIDIA H200、24 小时的实际运行时间、约 1,100 词的提示词，以及一份预装工具的参考说明；没有子智能体，也没有人类指导设计。

我们用本文所述的加速版生物分子模型，让 3 个 Claude 模型（Mythos 5.1、Mythos 5 和 Opus 5）针对 16 个靶点运行。我们按[ipSAE](https://www.biorxiv.org/content/10.1101/2025.02.10.637595v2) 给设计打分，这是一种<i>计算机模拟</i>得分，已被证明可预测湿实验中的结合情况。在 16 个靶点上取平均，3 个 Claude 模型给出的中位得分设计与最高得分设计，其 ipSAE 值与我们先前 Mythos 5.1 的实验结果大致相当，而所用 GPU 小时数少了约两个数量级。我们还核算了 Claude 的 token 成本，发现 GPU 与 token 合计花费约 150 美元，就能达到与先前实验相当的<i>计算机模拟</i>表现。

![单个 Claude 模型仅用一块 NVIDIA H200 和 24 小时实际运行时间，就设计出从头 蛋白质结合物，其计算机模拟 结合得分与我们此前的 Mythos 5.1 实验（虚线）相当，而后者可以调用子智能体、并使用约 100 倍的 GPU 小时数。每条曲线代表一个 Claude 模型编排加速版生物分子模型所得 ipSAE 得分（计算机模拟结合得分）的中位数（上图）或最大值（下图）。我们展示得分与 GPU 估计花费（左）、token 花费（中）及两者合计（右）的关系。结果在 16 个靶点上取平均，每个靶点最多 5 次独立运行。](../../media/221258aa7f6d.webp)

<em>单个 Claude 模型仅用一块 NVIDIA H200 和 24 小时实际运行时间，就设计出<i>从头 </i>蛋白质结合物，其<i>计算机模拟 </i>结合得分与我们此前的 Mythos 5.1 实验（虚线）相当，而后者可以调用子智能体、并使用约 100 倍的 GPU 小时数。每条曲线代表一个 Claude 模型编排加速版生物分子模型所得 ipSAE 得分（<i>计算机模拟</i>结合得分）的中位数（上图）或最大值（下图）。我们展示得分与 GPU 估计花费（左）、token 花费（中）及两者合计（右）的关系。结果在 16 个靶点上取平均，每个靶点最多 5 次独立运行。</em>

## 与 Adaptyv Bio 联合发起蛋白质设计竞赛

上述优化帮助我们更高效地预测与设计分子，同时解锁了原本因资源门槛而无法实现的能力。为展示它们带来的提升、以及 Claude 对分子设计更广泛的影响，我们正与 Adaptyv Bio 合作发起[一项蛋白质设计竞赛](https://proteinbase.com/competitions/anthropic-adaptyv-2026)。我们选定了 5 个处于当今蛋白质设计能力前沿的问题，包括物种交叉反应性、pH 敏感性、肽-MHC 特异性等挑战，以及 GPCR 这类困难靶点。

我们将与 Adaptyv 团队一起，对社群提交的 5,000 多个设计针对这些问题进行实验验证。我们会为参与的研究者提供最高 100 万美元的 Claude 额度，以及在 Adaptyv 进行实验验证的额外资金；Modal 将提供最高 25 万美元的算力额度，Twist Bioscience 将为竞赛提供 DNA。更多信息（含参与资格标准）见（[此处](https://proteinbase.com/competitions/anthropic-adaptyv-2026)）及（[在此申请](https://docs.google.com/forms/d/e/1FAIpQLSc0Hz1ZWYTt_wkn76ViVxDghmEhG_OeVEcj9YGHxLWqxF1kWw/viewform?usp=dialog)）。

我们还已开始通过生命科学验证计划，为生命科学家提供前沿 AI 能力以支持生物学相关工作。我们近期吸纳了首批机构，并于今天开放该计划的公开测试。更多信息见（[此处](https://www.anthropic.com/news/life-sciences-verification-program)）。

### 延伸阅读

以下资源提供关于上述结果的更多技术细节与更详尽的信息：

- [蛋白质设计竞赛页面](https://proteinbase.com/competitions/anthropic-adaptyv-2026)与[申请表](https://docs.google.com/forms/d/e/1FAIpQLSc0Hz1ZWYTt_wkn76ViVxDghmEhG_OeVEcj9YGHxLWqxF1kWw/viewform)；
- [专用分子模型代码](https://github.com/anthropics/uplifting-biomolecular-modeling)；
- [技术报告](https://assets.claude.com/e96b5807039a88168733d9687afe41dfbbd5de13.pdf)。
